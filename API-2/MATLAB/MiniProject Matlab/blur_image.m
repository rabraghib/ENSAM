function blurred_image = blur_image(imageData, filter_size)
% filter moyenneur de taille filter_size x filter_size
    blurred_image = zeros(size(imageData));
    for i = 1:size(imageData, 1)
    for j = 1:size(imageData, 2)
      i_min = max(1, i - floor(filter_size / 2));
      i_max = min(size(imageData, 1), i + floor(filter_size / 2));
      j_min = max(1, j - floor(filter_size / 2));
      j_max = min(size(imageData, 2), j + floor(filter_size / 2));

      squareValues = imageData(i_min:i_max, j_min:j_max, :);
      sum_red = sum(sum(squareValues(:, :, 1)));
      sum_green = sum(sum(squareValues(:, :, 2)));
      sum_blue = sum(sum(squareValues(:, :, 3)));

      blurred_image(i, j, 1) = sum_red / ((i_max-i_min)*(j_max-j_min));
      blurred_image(i, j, 2) = sum_green / ((i_max-i_min)*(j_max-j_min));
      blurred_image(i, j, 3) = sum_blue / ((i_max-i_min)*(j_max-j_min));
    end
    end

    blurred_image = uint8(blurred_image);
end
