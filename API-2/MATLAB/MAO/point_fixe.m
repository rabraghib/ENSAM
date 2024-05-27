function [x, n] = point_fixe(g, x0, epsilon)
    x = x0;
    n = 0;
    while abs(g(x) - x) > epsilon
        % if nMax > 0 && (n >= nMax)
        %    break;
        % end
        x = g(x);
        n = n + 1;
    end
end
