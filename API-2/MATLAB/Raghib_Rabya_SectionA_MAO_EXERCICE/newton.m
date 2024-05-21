function [x, n] = newton(f, df, x0, epsilon, nMax)
    x = x0;
    n = 0;
    while abs(f(x)) > epsilon
        if nMax > 0 && (n >= nMax)
           break;
        end
        x = x - f(x) / df(x);
        n = n+1;
    end
end
