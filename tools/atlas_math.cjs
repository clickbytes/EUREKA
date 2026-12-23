/**
 * Compile the offline atlas with KaTeX 0.16.22. The editable source of each
 * line is the TeX annotation in its MathML. For new material, put one or
 * more <code>TeX source</code> lines inside a div.eq, or use code.tex inline.
 * Escape <, > and & as in any HTML text. No runtime library is shipped.
 */
const fs = require('node:fs');
const path = require('node:path');
const katex = require('katex');

const file = path.resolve(__dirname, '../atlas/sto.html');
const original = fs.readFileSync(file, 'utf8');
const groups = [];
const inline = [];

function source(encoded) {
  return encoded.replaceAll('&lt;', '<').replaceAll('&gt;', '>').replaceAll('&quot;', '"')
    .replaceAll('&#x27;', "'").replaceAll('&amp;', '&').trim();
}

function compile(tex, displayMode) {
  if (!tex) throw new Error('Empty formula');
  const html = katex.renderToString(tex, {
    displayMode, output: 'mathml', strict: 'error', throwOnError: true, trust: false,
  });
  const result = html.match(/^<span class="katex">(<math .*<\/math>)<\/span>$/s);
  if (!result) throw new Error('Unexpected KaTeX output');
  return result[1];
}

const displays = original.replace(/<div class="eq">([\s\S]*?)<\/div>/g, (_, content) => {
  const lines = [];
  const residue = content.replace(/<math [^>]+>.*?<annotation encoding="application\/x-tex">([^<]+)<\/annotation><\/semantics><\/math>|<code>([^<]+)<\/code>/gs,
    (_, annotation, code) => {
      lines.push(source(annotation ?? code));
      return '';
    });
  if (residue.trim() || !lines.length) throw new Error('Unrecognized display at block ' + groups.length);
  groups.push(lines);
  return '<div class="eq">\n' + lines.map(line => compile(line, true)).join('\n') + '\n</div>';
});

const updated = displays.replace(/<math xmlns="http:\/\/www.w3.org\/1998\/Math\/MathML">.*?<annotation encoding="application\/x-tex">([^<]+)<\/annotation><\/semantics><\/math>|<code class="tex">([^<]+)<\/code>/gs,
  (_, annotation, code) => {
    const tex = source(annotation ?? code);
    inline.push(tex);
    return compile(tex, false);
  });

if (process.argv.includes('--write')) {
  fs.writeFileSync(file, updated);
} else if (original !== updated) {
  throw new Error('Stale math. Run node tools/atlas_math.cjs --write');
}

if (process.argv.includes('--tex')) {
  const lines = [
    String.raw`\documentclass[11pt]{article}`,
    String.raw`\usepackage[cmex10]{amsmath}\usepackage{amssymb}`,
    String.raw`\begin{document}`,
  ];
  for (const group of groups) {
    lines.push(String.raw`\[\begin{gathered}`, group.join(' \\\\\n'), String.raw`\end{gathered}\]`);
  }
  for (const tex of inline) lines.push('\\(' + tex + '\\)\\par');
  lines.push('\\end{document}');
  console.log(lines.join('\n'));
} else {
  console.log('PASS', groups.length, 'blocks,', groups.flat().length, 'display lines,', inline.length, 'inline expressions');
}
