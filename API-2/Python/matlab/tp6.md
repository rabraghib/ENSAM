## Matlab Cheatsheet: TP N° 6 - Résolution des systèmes linéaires

### Introduction

Dans ce TP, nous allons voir comment résoudre un système des équations linéaires de type :

```MATLAB
AX = B
```

où :

- n est le nombre d'inconnues x1,…,xn et m le nombre d'équations.
- A est appelée matrice de coefficients et X le vecteur solution.

### Résolution du système

Si m=n, A est une matrice carrée et si le déterminant de A est non nul, alors A est inversible :

La solution donc est: X = A^-1 AX = A^-1 B.

### Exemple

En utilisant Matlab, nous allons résoudre le système linéaire suivant:

```MATLAB
>> X = inv(A)*B
X =
2.3333
2.6667
>> rats(X) % rats : approximation rationnelle
ans =
7/3
8/3
```

L'opérateur anti-slash, `\`, donne systématiquement le résultat.

### Remarque

- Dans le cas où le système d'équations n'admet pas de solution : le résultat obtenu par A\B sera faux.
- Dans le cas d'une infinité de solutions, l'opérateur \ donnera une solution parmi les solutions possibles.

### Théorème de Kronecker-Capelli

Un système d'équations linéaires à n variables, de la forme AX = b, possède une solution si et seulement si le rang de la matrice des coefficients A est égal à celui de la matrice augmentée (A_b).

```MATLAB
if rank(A) == rank([ A B ])
  X = rats(A\B)
else
  disp('Pas de solution')
end
```

- si n = rang(A), la solution est unique ; (n=dim(Rn))
- sinon, il existe une infinité de solutions.

### Exemples en Matlab

**1. Exemple d'un système avec une solution unique**

```MATLAB
%{
  2𝑥1 − 𝑥2 = 2
  𝒙𝟏 + 𝒙𝟐 = 𝟓
}%
>> A = [2 -1 ; 1 1];
>> B = [2 ; 5] ;
>> rank(A), rank([ A B ])
ans =
2
ans =
2
%on constate que : rang(A)= rang(A_b)= dim(R2)=2 --> solution unique
X = rats(A\B) % !!!!! Vecteur de Chaine de caractère
X =
7/3
8/3
% pour s’assurer que la solution est vraie
>> A*(A\B)
ans =
2.0000
5.0000
% attention A*X ne peux pas faire la faire parce que X est un char
% X est rats(A\B) c’est une chaine de caractère qui représente la valeur
% de X sous forme rationnelle
>> A*X
ans =
Columns 1 through 11
32 32 32 32 32 32 54 47 51 32 32
64 64 64 64 64 64 111 94 102 64 64
Columns 12 through 14
32 32 32
64 64 64
```

**2. Exemple d'un système avec ensemble infinie de solutions**

```MATLAB
%{
  2𝑥1 + 3𝑥2 + 4𝑥3 = 4
  𝒙𝟏 + 𝒙𝟐 + 𝒙𝟑 = 𝟓
}%
>> A = [2 3 4 ; 1 1 1] ;
>> B = [4 ; 5] ;
>> r1 = rank(A), r2 = rank([ A B ])
r1 =
2
r2 =
2
%on constate que: rang(A)= rang(A|b)= 2= dim(R3)-1 --> dim(ker(A))=1
% --> solution : espace affine de dimension 1 (une droite)
>> X = rats(A\B)
X =
8
0
-3
% le système donne une solution parmi l’ensemble infinie de solution
%vérification de la solution
A*(A\B)
ans =
4.0000
5.0000
```

**3. Exemple d'un système qui ne possède aucune solution**

```MATLAB
%{
  𝒙𝟏 + 𝟐𝒙𝟐 + 𝟑𝒙𝟑 = 𝟏𝟐
  𝟑𝒙𝟏 + 𝟐𝒙𝟐 + 𝒙𝟑 = 𝟏𝟓
  3𝒙𝟏 + 𝟒𝒙𝟐 + 𝟕𝒙𝟑 = 𝟏𝟑
  10𝒙𝟏 + 9𝒙𝟐 + 8𝒙𝟑 = 17
}%
A = [1 2 3 ; 3 2 1; 3 4 7;10 9 8] ;
B = [12 ; 15 ; 13; 17] ;
>> rank(A), rank([ A B ])
ans =
3
ans =
4
% rang(A)≠rang(A|B) --> d’après le théorème : pas de solution
>> X = A\B
X =
1.0887
-0.2527
1.5349
% le X ici n’est pas une solution vous pouvez vérifier que A*x ≠ B
A*X
ans =
5.1882
4.2957
13.0000
20.8925
```

### Conclusion

Avant d'appliquer la syntaxe inv(A)\*B ou bien A\B, il faut étudier l'ensemble de solution du système linéaire en appliquant le théorème, sinon Matlab peut vous donner une solution erronée !!!.

Voici un script qui permet de vérifier l'existence et l'unicité de la solution

```MATLAB
%vérification de l'existence et l’unicité de la solution
if rank(A)== rank([ A B ])
  s=size(A) ; %s contient le nombre d'?quations et le nombre de variables
  if rank(A) == s(2) % s(2) c'est la dim de l'espace vectoriel
    disp('solution unique')
  else
    disp(['une infinite de solution : espace affine de dim : '
    num2str(s(2)-rank(A))])
  end
else
  disp('pas de solution')
end
```

### Fonction linsolve()

Soit le système linéaire (S) suivant:

```MATLAB
(S) : {
  𝑥 + 𝑦 + 2𝑧 = 3
  𝑥 + 2𝑦 + 𝑧 = 1
  2𝑥 + 𝑦 + 𝑧 = 0
}
```

La fonction linsolve peut résoudre le système:

```MATLAB
>> A= [ 1 1 2; 1 2 1; 2 1 1];
>> b= [ 3 1 0];
>> linsolve(A,b)
ans =
-1
0
2
```

**Remarque**

La fonction linsolve rencontre les mêmes problèmes que l'opérateur \, en effet ; la fonction renvoie une solution pour un système qui n'a pas de solution

```MATLAB
%Exemple d’un système sans solution :
% x1 + 2x2 + 3x3 = 12
% 3x1 + 2x2 + x3 = 15
% 3x1 + 4x2 + 7x3 = 13
% 10x1 + 9x2 + 8x3 = 17
A = [1 2 3 ; 3 2 1; 3 4 7;10 9 8] ;
B = [12 ; 15 ; 13; 17] ;
linsolve(A,B)
```

## Matlab Cheatsheet: TP N° 7 - Résolution des équations différentielles

### Introduction

Ce TP présente la fonction `ode23` pour résoudre les équations différentielles ordinaires (EDO) d'ordre supérieur ou égal à 1. Elle utilise la méthode de Dormand-Prince qui est un algorithme de Runge-Kutta d'ordre 2-3.

### Syntaxe

```MATLAB
[t, y] = ode23(@(t,y) f(t,y), tspan, y0, options)
```

- `@(t,y) f(t,y)` : Fonction définissant l'EDO.
- `tspan` : Intervalle de temps sur lequel résoudre l'EDO.
- `y0` : Condition initiale.
- `options` : Structure d'options (optionnel).

### Exemples

**Exemple 1 : Équation différentielle d'ordre 1**

Résolution de l'équation `y' = 2t` dans l'intervalle [0 5] avec la condition initiale `y(0) = 5`.

```matlab
tspan = [0 5];
y0 = 5;
[t, y] = ode23(@(t,y) 2*t, tspan, y0);
plot(t,y);
```

**Exemple 2: Système d'équations différentielles**

Résolution du système d'équations suivant :

```MATLAB
%{
  y1' = 2y1 + y2 + 5y3 + e^(-2t)
  y2' = -3y1 - 2y2 - 8y3 + 2e^(-2t) - cos(3t)
  y3' = 3y1 + 3y2 + 2y3 + cos(3t)
}%
```

avec `y1(0) = 1`, `y2(0) = -1`, `y3(0) = 0` et `t ∈ [0, π/2]`.

```matlab
function Fv=funsys(t,Y)
Fv(1,1)=2*Y(1)+Y(2)+5*Y(3)+exp(-2*t);
Fv(2,1)=-3*Y(1)-2*Y(2)-8*Y(3)+2*exp(-2*t)-cos(3*t);
Fv(3,1)=3*Y(1)+3*Y(2)+2*Y(3)+cos(3*t);
end
tspan = [0 pi/2];
y0 = [1; -1; 0];
[tv,Yv]=ode23('funsys',tspan,y0);
plot(tv,Yv(:,1),'+',tv,Yv(:,2),'x',tv,Yv(:,3),'o');
hold;
grid;
title('Example 2');
text(0.3,14,'-+- y_1');
text(0.3,10,'-x- y_2');
text(0.3,-12,'-o- y_3');
xlabel('time');
hold off;
```

**Exemple 3 : Équation différentielle d'ordre 2**

Résolution de l'équation `y'' + 2y' + y = 2e^(-x)`.

```matlab
function dy = eqdiff2(t,y)
dy(1,:)=-2.*y(1)-y(2)+2.*exp(-t);
dy(2,:)=y(1);
end
tspan = [0 10];
y0 = [3 1];
[t,y]=ode23('eqdiff2',tspan,y0);
plot(t,y);
```

### Options

L'argument `options` permet de spécifier des options pour le solveur `ode23`.

- `RelTol` et `AbsTol`: Tolérances relatives et absolues pour l'erreur.
- `MaxIter`: Nombre maximal d'itérations.
- `Events`: Fonction définissant des événements à surveiller.

### Remarque

Pour les équations différentielles d'ordre supérieur, il faut les réécrire sous forme d'un système d'équations différentielles d'ordre 1.

### Conclusion

La fonction `ode23` est un outil puissant pour résoudre des équations différentielles ordinaires. Il est important de choisir les options appropriées pour obtenir des résultats précis et efficients.

## Matlab Cheatsheet: TP N° 8 - Polynômes, fractions rationnelles

## Matlab Cheatsheet: TP N° 8 - Polynômes, fractions rationnelles (Summary)

### I- Polynômes

**a. Définition d'un polynôme:**

- Un polynôme est défini par un vecteur de coefficients, où chaque coefficient représente la puissance correspondante de x.
- `p = [3 -5 2]` définit le polynôme P(x) = 3x^2 - 5x + 2.

**b. Racine d'un polynôme:**

- `roots(p)` trouve les racines du polynôme représenté par le vecteur `p`.
- `roots([3 -5 2])` est équivalent à `roots(p)`.

**c. Détermination des coefficients à partir des racines:**

- `poly(a)` donne le polynôme dont les racines sont les éléments du vecteur `a`.
- `a = [1 2]; poly(a)` donne le polynôme x^2 - 3x + 2 dont les racines sont 1 et 2.

**d. Produit de deux polynômes:**

- `conv(p1, p2)` calcule le produit des polynômes représentés par les vecteurs `p1` et `p2`.
- `conv(conv(p1, p2), p3)` calcule le produit de trois polynômes.

**e. Division de deux polynômes:**

- `[q, r] = deconv(c, b)` donne le quotient `q` et le reste `r` de la division euclidienne de A(x) par B(x), où A et B sont représentés par les vecteurs `c` et `b`.

### f. Evaluation d'un polynôme en un point

- `P_X0 = polyval(p, X0)` calcule la valeur du polynôme `p` en un point `X0`.
- `polyvalm(p, A)` calcule la valeur du polynôme `p` pour chaque élément de la matrice `A`.

**g. Représentation graphique d'un polynôme:**

- `plot(x, polyval(p, x))` trace la courbe du polynôme `p` dans l'intervalle défini par `x`.
- `fplot('3*x^2 - 5*x + 2', [0 2])` trace la courbe du polynôme 3x^2 - 5x + 2 dans l'intervalle [0, 2].

**h. Dérivation d'un polynôme:**

- `q = polyder(p)` dérive le polynôme `p`.
- `[q, d] = polyder(a, b)` dérive le produit des polynômes `a` et `b`.

**i. Intégration d'un polynôme:**

- `I = diff(polyval(polyint(p), [-1 3]))` calcule l'intégrale du polynôme `p` dans l'intervalle [-1, 3].
- `I = diff(polyval(polyint(conv(p, v)), [0 2])))` calcule l'intégrale du produit `p(x)*v(x)` dans l'intervalle [0, 2].

## Matlab Cheatsheet: TP N° 8 - Polynômes, fractions rationnelles (Summary) (continued)

### II- Fractions rationnelles: Décomposition en éléments simples

**a. Définition:**

La décomposition en éléments simples d'une fraction rationnelle permet de l'exprimer comme une somme de fractions ayant pour dénominateurs des puissances de polynômes irréductibles et pour numérateurs des polynômes de degré inférieur au degré du dénominateur.

**b. Fonction `residue`:**

La fonction `residue(n, d)` décompose une fraction rationnelle `n/d` (où `n` et `d` sont des vecteurs représentant les polynômes du numérateur et du dénominateur, respectivement) en éléments simples. Elle renvoie trois vecteurs:

- `r`: Vecteur des pôles (racines du dénominateur)
- `p`: Vecteur des coefficients des numérateurs des fractions élémentaires
- `k`: Vecteur des degrés des puissances de chaque pôle

**Exemple:**

```matlab
>> n = [6]; % polynôme du numérateur
>> d = [1 6 11 6 0]; % polynôme du dénominateur
>> [r, p, k] = residue(n, d)
r =
-1.0000
3.0000
-3.0000
1.0000
p =
-3.0000
-2.0000
-1.0000
0
k =
[ ]
```

Interprétation: La fraction rationnelle `n/d` peut être décomposée comme suit:

```
n/d = (-3)/(x + 1) + (-2)/(x + 3) + (-1)/(x - 3) + (1)/(x - 1)
```
