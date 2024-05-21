function [x, n] = dichotomy(f,a,b,e, nMax)
    n = 0;
    while ((b - a) > e)
        if nMax > 0 && (n >= nMax)
           break;
        end
        x = (a + b)/2;
        if (f(x) == 0)
            a = x;
            b = x;
        elseif (f(x) * f(a) < 0)
            b = x;
        else
            a = x;
        end
        n = n+1;
    end
    x = (a + b)/2; 
end

