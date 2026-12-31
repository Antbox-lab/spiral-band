#!/usr/bin/env node
/**
 * 用 GitHub 真正用的引擎（MathJax 3）编译一批公式片段。
 * 输入：JSON 文件，[{ "file": ..., "line": ..., "tex": ... }, ...]
 * 输出：标准输出 JSON，[{ "i": 序号, "err": "错误信息" }]；全部通过则 []
 * 依赖：npm i mathjax-full
 */
const fs = require('fs');
const { mathjax } = require('mathjax-full/js/mathjax.js');
const { TeX } = require('mathjax-full/js/input/tex.js');
const { SVG } = require('mathjax-full/js/output/svg.js');
const { liteAdaptor } = require('mathjax-full/js/adaptors/liteAdaptor.js');
const { RegisterHTMLHandler } = require('mathjax-full/js/handlers/html.js');

const adaptor = liteAdaptor();
RegisterHTMLHandler(adaptor);
const doc = mathjax.document('', {
  InputJax: new TeX({
    packages: ['base', 'ams', 'newcommand', 'configmacros', 'noundefined', 'autoload'],
    formatError: (jax, err) => { throw err; },
  }),
  OutputJax: new SVG({ fontCache: 'none' }),
});

const frags = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const bad = [];
frags.forEach((f, i) => {
  try {
    doc.convert(f.tex, { display: f.tex.startsWith('$$') });
  } catch (e) {
    bad.push({ i, file: f.file, line: f.line, err: String(e.message).replace(/\s+/g, ' ').slice(0, 120), tex: f.tex.slice(0, 100) });
  }
});
process.stdout.write(JSON.stringify(bad));
