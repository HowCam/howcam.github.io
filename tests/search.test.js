"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const ROOT = path.resolve(__dirname, "..");
const { createEngine, _helpers } = require(
  path.join(ROOT, "docs", "assets", "search", "engine.js")
);

function loadDataset() {
  const searchDir = path.join(ROOT, "site", "search");
  const manifestPath = path.join(searchDir, "search_index.json");
  assert.ok(
    fs.existsSync(manifestPath),
    "site/search/search_index.json missing; run `mkdocs build` first"
  );
  const manifest = JSON.parse(fs.readFileSync(manifestPath, "utf8"));
  const custom = manifest.config.custom;
  const vocab = JSON.parse(
    fs.readFileSync(path.join(searchDir, custom.vocab), "utf8")
  );
  const pinyin = JSON.parse(
    fs.readFileSync(path.join(searchDir, custom.pinyin), "utf8")
  );
  const docs = [];
  for (const shard of custom.shards) {
    const rows = JSON.parse(fs.readFileSync(path.join(searchDir, shard), "utf8"));
    for (const row of rows) docs.push(row);
  }
  return { manifest, docs, vocab, pinyin };
}

const dataset = loadDataset();

function makeEngine() {
  return createEngine({
    docs: dataset.docs,
    vocab: dataset.vocab,
    pinyin: null
  });
}

// Mimics the lazy pinyin loading done by worker.js.
function search(engine, query) {
  let result = engine.search(query);
  let loadedPinyin = false;
  if (result.needsPinyin && !engine.hasPinyin()) {
    engine.setPinyin(dataset.pinyin);
    loadedPinyin = true;
    result = engine.search(query);
  }
  return { result, loadedPinyin };
}

function topLocations(result, count) {
  return result.items.slice(0, count || 3).map((group) => group[0].location);
}

test("index contains clean markdown pages and no HTML/TeX noise", () => {
  assert.ok(dataset.docs.length > 3000);
  const manifest = dataset.manifest;
  assert.equal(manifest.version, 1);
  assert.equal(manifest.config.custom.docCount, dataset.docs.length);
  assert.equal(manifest.docs.length, 0);
  assert.ok(dataset.pinyin.terms.hanshu);
  assert.ok(dataset.pinyin.cmap["函"]);
  assert.ok(dataset.vocab.c.includes("函数"));
  assert.ok(dataset.docs.every((doc) => !doc[3].includes("<p>")));
  assert.ok(dataset.docs.every((doc) => !doc[0].includes("/demos/")));
});

test("Chinese title and substring matches rank well", () => {
  const engine = makeEngine();
  const seq = search(engine, "数列").result;
  assert.equal(seq.items[0][0].location, "math/Sequence/");
  assert.ok(seq.items[0][0].title.includes("<mark>"));
  assert.equal(seq.suggest[0], "数列知识集锦");

  const ap = search(engine, "等差数列").result;
  assert.equal(ap.items[0][0].location, "math/Sequence/");

  const mono = search(engine, "函数单调性").result;
  assert.ok(topLocations(mono, 5).includes("math/senior/BX-1/C3-function/"));

  const sodium = search(engine, "钠").result;
  assert.ok(topLocations(sodium, 5).includes("chemistry/senior/BX-1/C2/U2-1/"));
});

test("multi-term queries prefer documents matching every term", () => {
  const engine = makeEngine();
  const result = search(engine, "数列 求和").result;
  assert.equal(result.items[0][0].location, "math/Sequence/");
});

test("prefix completion works for Latin and pinyin input", () => {
  const engine = makeEngine();
  const prefix = search(engine, "hans").result;
  assert.ok(prefix.items.length > 0);
  assert.ok(topLocations(prefix, 10).includes("math/senior/BX-1/C3-function/"));
});

test("pinyin search works and lazy-loads on demand", () => {
  const engine = makeEngine();
  const { result, loadedPinyin } = search(engine, "hanshu");
  assert.equal(loadedPinyin, true);
  assert.ok(result.items.length > 0);
  assert.ok(topLocations(result, 10).includes("math/senior/BX-1/C3-function/"));

  const derivative = search(engine, "daoshu").result;
  assert.equal(derivative.items[0][0].location, "math/Derivative/");
});

test("typo tolerance handles Latin, pinyin and Chinese homophones", () => {
  const engine = makeEngine();
  assert.equal(_helpers.damerauLevenshtein("hansuh", "hanshu", 2), 1);
  assert.equal(_helpers.damerauLevenshtein("functoin", "function", 2), 1);

  const pinyinTypo = search(engine, "hansuh").result;
  assert.ok(topLocations(pinyinTypo, 10).includes("math/senior/BX-1/C3-function/"));

  const homophone = search(engine, "导树").result;
  assert.equal(homophone.items[0][0].location, "math/Derivative/");

  const latinTypo = search(engine, "functoin").result;
  assert.ok(latinTypo.items.length > 0);
  assert.ok(topLocations(latinTypo, 5).includes("intro/format/"));
});

test("results use Material's grouped article/section shape", () => {
  const engine = makeEngine();
  const result = search(engine, "数列 求和").result;
  assert.ok(Array.isArray(result.items));
  for (const group of result.items) {
    assert.ok(Array.isArray(group));
    assert.ok(group.length >= 1);
    assert.ok(!group[0].location.includes("#"));
    for (const item of group) {
      assert.equal(typeof item.location, "string");
      assert.equal(typeof item.title, "string");
      assert.equal(typeof item.text, "string");
      assert.equal(typeof item.score, "number");
      assert.equal(typeof item.terms, "object");
    }
  }
  const top = result.items[0];
  assert.ok(top.some((item) => item.location.includes("#")));
  assert.ok(top.slice(1).some((item) => item.text.includes("<mark>")));
});

test("empty and unmatched queries return no items", () => {
  const engine = makeEngine();
  assert.deepEqual(search(engine, "").result.items, []);
  assert.deepEqual(search(engine, "   ").result.items, []);
  assert.deepEqual(search(engine, "zzzzqqqqxxxx").result.items, []);
});
