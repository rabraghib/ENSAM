function [U] = fibonacci(n)
    if n <= 1
        U = n;
    else
       U = fibonacci(n-1) + fibonacci(n-2);
    end
end