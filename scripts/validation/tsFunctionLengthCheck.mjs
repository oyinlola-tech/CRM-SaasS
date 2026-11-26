import fs from 'node:fs';
import path from 'node:path';
import ts from 'typescript';

const root = process.cwd();
const limit = 80;
const prune = new Set([
  '.git',
  'node_modules',
  '.venv',
  'target',
  'dist',
  '.next',
  'deps',
  'vendor',
  '_build',
  'build',
  '.gradle',
  '.swiftpm',
  '.build',
  '.bazelbsp',
]);
const issues = [];

function visitDirectory(directory) {
  for (const entry of fs.readdirSync(directory, { withFileTypes: true })) {
    if (entry.isDirectory()) {
      if (!prune.has(entry.name)) visitDirectory(path.join(directory, entry.name));
      continue;
    }
    if (!/\.(tsx?|jsx?)$/.test(entry.name)) continue;
    const filename = path.join(directory, entry.name);
    const scriptKind =
      entry.name.endsWith('.tsx') || entry.name.endsWith('.jsx')
        ? ts.ScriptKind.TSX
        : ts.ScriptKind.TS;
    const source = ts.createSourceFile(
      filename,
      fs.readFileSync(filename, 'utf8'),
      ts.ScriptTarget.Latest,
      true,
      scriptKind,
    );
    if (source.parseDiagnostics.length) {
      for (const diagnostic of source.parseDiagnostics) {
        const line = source.getLineAndCharacterOfPosition(diagnostic.start ?? 0).line + 1;
        issues.push(`${path.relative(root, filename)}:${line}: TypeScript parse error`);
      }
      continue;
    }
    function walk(node) {
      if (
        ts.isFunctionDeclaration(node) ||
        ts.isMethodDeclaration(node) ||
        ts.isConstructorDeclaration(node) ||
        ts.isArrowFunction(node) ||
        ts.isFunctionExpression(node)
      ) {
        const start = source.getLineAndCharacterOfPosition(node.getStart(source)).line;
        const end = source.getLineAndCharacterOfPosition(node.end).line;
        const size = end - start + 1;
        if (size > limit)
          issues.push(
            `${path.relative(root, filename)}:${start + 1}: function is ${size} lines (limit ${limit})`,
          );
      }
      ts.forEachChild(node, walk);
    }
    walk(source);
  }
}

visitDirectory(root);
if (issues.length) {
  for (const issue of issues) console.error(issue);
  process.exit(1);
}
