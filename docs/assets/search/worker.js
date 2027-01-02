/* Web Worker implementing Material for MkDocs' search message protocol. */
/* global importScripts, SearchEngine */
importScripts("engine.js");

var SEARCH_MESSAGES = {
  SETUP: 0,
  READY: 1,
  QUERY: 2,
  RESULT: 3
};

var engine = null;
var options = { suggest: false };
var setupPromise = null;
var pinyinPath = "data/pinyin.json";
var pinyinPromise = null;

// Worker lives at <base>/assets/search/worker.js, index at <base>/search/.
var SEARCH_BASE = new URL("../../search/", self.location.href);

function fetchJSON(relativePath) {
  var url = new URL(relativePath, SEARCH_BASE);
  return fetch(url).then(function (response) {
    if (!response.ok) {
      throw new Error("Search index request failed: " + response.status + " " + url);
    }
    return response.json();
  });
}

function setup(messageData) {
  options = messageData.options || { suggest: false };
  var config = messageData.config || {};
  var custom = config.custom || {};
  var shardPaths = custom.shards || [];

  pinyinPath = custom.pinyin || "data/pinyin.json";

  return Promise.all([
    fetchJSON(custom.vocab || "data/vocab.json")
  ].concat(shardPaths.map(fetchJSON))).then(function (results) {
    var vocab = results[0];
    var shards = results.slice(1);
    var docs = [];
    for (var i = 0; i < shards.length; i++) {
      for (var j = 0; j < shards[i].length; j++) docs.push(shards[i][j]);
    }
    engine = SearchEngine.createEngine({
      docs: docs,
      vocab: vocab,
      pinyin: null
    });
  });
}

function ensurePinyin() {
  if (!engine || engine.hasPinyin()) return Promise.resolve();
  if (!pinyinPromise) {
    pinyinPromise = fetchJSON(pinyinPath).then(function (pinyin) {
      engine.setPinyin(pinyin);
    }).catch(function (error) {
      console.warn("[search] failed to load pinyin index", error);
      pinyinPromise = null;
    });
  }
  return pinyinPromise;
}

self.addEventListener("message", function (event) {
  var message = event.data || {};
  var type = message.type;

  if (type === SEARCH_MESSAGES.SETUP) {
    if (!setupPromise) {
      setupPromise = setup(message.data || {}).catch(function (error) {
        console.error("[search] failed to initialise index", error);
        engine = null;
      });
    }
    setupPromise.then(function () {
      self.postMessage({ type: SEARCH_MESSAGES.READY });
    });
    return;
  }

  if (type === SEARCH_MESSAGES.QUERY) {
    var respond = function () {
      try {
        if (!engine) {
          self.postMessage({
            type: SEARCH_MESSAGES.RESULT,
            data: { items: [] }
          });
          return;
        }
        var query = String(message.data || "");
        var result = engine.search(query);
        if (result.needsPinyin && !engine.hasPinyin()) {
          ensurePinyin().then(function () {
            var retry = engine.search(query);
            delete retry.needsPinyin;
            if (!options.suggest) delete retry.suggest;
            self.postMessage({
              type: SEARCH_MESSAGES.RESULT,
              data: retry
            });
          });
          return;
        }
        delete result.needsPinyin;
        if (!options.suggest) delete result.suggest;
        self.postMessage({
          type: SEARCH_MESSAGES.RESULT,
          data: result
        });
      } catch (error) {
        console.warn("[search] query failed", error);
        self.postMessage({
          type: SEARCH_MESSAGES.RESULT,
          data: { items: [] }
        });
      }
    };

    if (setupPromise) setupPromise.then(respond);
    else respond();
  }
});
