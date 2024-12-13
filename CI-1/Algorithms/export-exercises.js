const fs = require('fs');
const path = require('path');

const dir = path.join(__dirname, 'TP-01-RABYA-RAGHIB');
const files = fs.readdirSync(dir);

const groupedFiles = files.reduce((acc, file) => {
  const { name } = path.parse(file);
  if (!acc[name]) {
    acc[name] = [];
  }
  acc[name].push(file);
  return acc;
}, {});

let result = `
## TP 01 - Partie 02
`;

for (const key in groupedFiles) {
  const files = groupedFiles[key];
  const exNumber = parseInt(key.split('-')[1]);
  const filesContent = files
    .map((file) => {
      const content = fs.readFileSync(path.join(dir, file), 'utf8');
      const extension = path.extname(file).replace('.', '');
      const title = extension === 'py' ? 'Python' : 'Langage C';
      return `
### Exercice ${exNumber} - ${title}

\`\`\`${extension}
${content}
\`\`\`
`;
    })
    .join('\n');

  result += `
${filesContent}
`;
}

fs.writeFileSync(path.join(__dirname, 'TP-01-RABYA-RAGHIB.md'), result);
