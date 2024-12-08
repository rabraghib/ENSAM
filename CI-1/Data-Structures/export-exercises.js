// for each file TD-01/ex-0{i}.c (i = 1-9) and TD-01/ex-10.c
// append its content to the result string

const fs = require('fs');
const path = require('path');

const result = [];

for (let i = 1; i <= 10; i++) {
  const filePath = path.join(__dirname, `TD-01/ex-${i < 10 ? `0${i}` : i}.c`);
  const fileContent = fs.readFileSync(filePath, 'utf8');
  result.push(fileContent);
}

const resultString = result
  .map((code, i) => {
    return `
## Exercice ${i + 1}

\`\`\`c
${code}
\`\`\`
`;
  })
  .join('\n');

fs.writeFileSync(path.join(__dirname, 'EXOS.md'), resultString);
