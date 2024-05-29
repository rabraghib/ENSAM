a = input('Donner a: ');
b = input('Donner b: ');
c = input('Donner c: ');

delta = b^2 - 4*a*c;
if delta < 0
   sprintf('Aucun racine reel')
elseif delta == 0
    x = (-b)/(2*a);
    sprintf('Les racines sont x=%f', x) 
else
    deltaSqrt = sqrt(delta);
    x1 = (-b + deltaSqrt)/(2*a);
    x2 = (-b - deltaSqrt)/(2*a);
    sprintf('Les racines sont x1=%f x2=%f', x1, x2)   
end


function [vargout] = smya() 



end