
f = @(x) x^3 + 9*x - 10;
df = @(x) 2*x + 9;

g = @(x) 10/9 - (x^3)/9;

tolerance = 1e-6;

% Question 3
[x, n] = dichotomy(f, 0, 3, tolerance, 3);

fprintf('Solution par dichotomie sur [0, 3]: x = %.6f\n', x);
fprintf("Nombre d'iterations: %d\n", n);
fprintf('\n');


% Question 4
[x, n] = dichotomy(f, 0, 2, tolerance, -1);

fprintf('Solution par dichotomie sur [0, 2]: x = %.6f\n', x);
fprintf("Nombre d'iterations: %d\n", n);
fprintf('\n');

% Question 5
[x, n] = newton(f, df, -1, tolerance, 3);

fprintf('Solution par newton avec x0=-1: x = %.6f\n', x);
fprintf("Nombre d'iterations: %d\n", n);
fprintf('\n');

% Question 6
[x, n] = newton(f, df, -1/2, tolerance, 3);

fprintf('Solution par newton avec x0=-1/2: x = %.6f\n', x);
fprintf("Nombre d'iterations: %d\n", n);
fprintf('\n');


% Question 7
[x, n] = point_fixe(g, 1.125, tolerance, 4);

fprintf('Solution par point-fixe avec x0=1.125: x = %.6f\n', x);
fprintf("Nombre d'iterations: %d\n", n);
fprintf('\n');

