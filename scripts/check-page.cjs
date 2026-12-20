// Exercise the page's own calculation and interaction code without a browser.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const html = fs.readFileSync(path.join(__dirname, "../docs/AI豆子.html"), "utf8");
const nodes = new Map();
for (const [tag, id] of html.matchAll(/<[^>]+\bid="([^"]+)"[^>]*>/g)) {
  assert.ok(!nodes.has(id), "重复的元素 ID " + id);
  const value = tag.match(/value="([^"]+)"/)?.[1] ?? "";
  nodes.set(id, {
    value, defaultValue: value,
    setAttribute(name, attr) { this[name] = attr; },
  });
}
function getElementById(id) {
  assert.ok(nodes.has(id), "缺少元素 " + id);
  return nodes.get(id);
}
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
vm.runInNewContext(script, { document: { getElementById } }, { timeout: 2000 });
const read = id => getElementById(id).textContent;
function change(id, value) {
  const element = getElementById(id);
  element.value = String(value);
  element.oninput();
}

assert.equal(read("goal"), "7.52 个月高价");
assert.equal(read("realValue"), "45.36 亿");
assert.equal(read("imaginedValue"), "77.76 亿");
const late = read("need");
getElementById("early").onclick();
assert.equal(getElementById("early")["aria-pressed"], "true");
assert.ok(parseFloat(read("need")) < parseFloat(late));
change("real", 0);
assert.equal(read("realValue"), "不适用市盈率");
change("high", 15);
assert.equal(read("goal"), "全年高价仍不足");
getElementById("reset").onclick();
assert.equal(read("need"), late);
assert.equal(read("realValue"), "45.36 亿");

assert.equal(read("paperBase"), "-6.25%");
assert.equal(read("paperPeak"), "+31.25%");
assert.equal(read("paperNeed"), "11.52 倍");
change("paperPrice", 38);
assert.ok(parseFloat(read("paperNeed")) > 14);
change("paperPrice", 20);
change("paperAlt", 0);
change("paperEps", 2);
assert.equal(read("paperNeed"), "10.00 倍");
assert.equal(read("paperBase"), "0.00%");
getElementById("paperReset").onclick();
assert.equal(read("paperNeed"), "11.52 倍");
console.log("东瑞与纸厂练习的初值、交互、边界和重置均通过。");
