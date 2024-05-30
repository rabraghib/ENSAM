subplot(2,2,1);
fplot(@(x) sin(x), [-pi, pi]);
title('sin(x)');

subplot(2,2,2);
fplot(@(x) sin(2*x), [-pi, pi]);
title('sin(2*x)');

subplot(2,2,3);
fplot(@(x) cos(3*x), [-pi, pi]);
title('cos(3*x)');

...    hello
...dsds
subplot(2,2,4);
fplot(@(x) cos(10*x), [-pi, pi]);
title('cos(10*x)');
...    hello
...dsds
    