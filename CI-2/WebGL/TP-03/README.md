# TP 03 WebGL: Textures

This document outlines the practical work for applying textures to your WebGL project.

## Recall: Last TP's Result

In our last session, you successfully created and rendered 2D shapes with solid colors. Your result probably looked something like this:

![TP-03 Starter](./starter.png)

## Objective: Adding Textures

Our goal for this TP is to move from solid colors to texturing. We will learn how to load an
image and apply it to our 2D shapes. The core steps involve:

- **UV Coordinates:** Defining how 2D image coordinates map to your 2D model's vertices.
- **Shaders:** Modifying the vertex and fragment shaders to handle these new coordinates.
- **JavaScript:** Loading the image file and passing it to the shader as a "sampler".

## Adding Another Textured Element

```js
// Preparing data
const positions = new Float32Array([ ... ]);
const texCoords = new Float32Array([ ... ]);
let posBuf = initBuffer(gl, win1Positions);
let texCoordBuf = initBuffer(gl, win1TexCoords);


function onTextureLoad() {
  // ...

  // vertexCount is the number of vertices to draw
  drawTexture(posBuf, texCoordBuf, texture, vertexCount);
}

// Load texture
texture = loadImageTexture(gl, 'path/to/your/image.png', onTextureLoad);
```

### Example: 1st Window

```js
// prettier-ignore
const win1Positions = new Float32Array([
  -0.55, 0.2, 0.0,
  -0.55, -0.1, 0.0,
  -0.25, -0.1, 0.0,
  -0.55, 0.2, 0.0, -0.25, -0.1, 0.0, -0.25, 0.2, 0.0,
]);
// prettier-ignore
const win1TexCoords = new Float32Array([
  // 1er triangle
  0.0, 1.0, // haut gauche
  0.0, 0.0, // bas gauche
  1.0, 0.0, // bas droit
  // 2ème triangle
  0.0, 1.0, // haut gauche
  1.0, 0.0, // bas droit
  1.0, 1.0  // haut droit
]);
let win1PosBuf = initBuffer(gl, win1Positions);
let win1TexCoordBuf = initBuffer(gl, win1TexCoords);

function onTextureLoad() {
  // ...

  drawTexture(win1PosBuf, win1TexCoordBuf, textureWin, 6);
}

textureWin = loadImageTexture(gl, 'assets/win.jpg', onTextureLoad);
```

## Your Mission: Texture Your Project

Now it's your turn. <br />
Your task is to apply these texturing techniques to complete the full 2D project from the last TP.

## Final Result (Goal)

![TP-03 Final](./starter.png)
