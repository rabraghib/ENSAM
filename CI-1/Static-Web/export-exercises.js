const fs = require('fs');
const path = require('path');

const supportedExtensions = {
  '.html': 'html',
  '.css': 'css',
};

for (let i = 0; i < 4; i++) {
  const tpName = `TP-0${i + 1}`;
  const baseDir = path.join(__dirname, tpName);
  const outputFile = path.resolve(__dirname, `${tpName}.md`);

  let markdownContent = ``;

  function processDirectory(dir) {
    const entries = fs.readdirSync(dir, { withFileTypes: true });

    for (const entry of entries) {
      const fullPath = path.join(dir, entry.name);
      if (entry.isDirectory()) {
        processDirectory(fullPath);
      } else if (entry.isFile()) {
        const ext = path.extname(entry.name);
        if (supportedExtensions[ext]) {
          const relPath = path.relative(baseDir, fullPath);
          const content = fs.readFileSync(fullPath, 'utf8');
          const language = supportedExtensions[ext];

          markdownContent += `## ${relPath}\n\n\`\`\`${language}\n${content}\n\`\`\`\n\n`;
        }
      }
    }
  }

  processDirectory(baseDir);

  fs.writeFileSync(outputFile, markdownContent, 'utf8');
}
