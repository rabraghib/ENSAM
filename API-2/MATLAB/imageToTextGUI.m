function imageToTextGUI
    % Create the main GUI window
    fig = figure('Name', 'Image to Text Converter', 'NumberTitle', 'off', ...
        'Position', [100, 100, 1000, 1000], 'MenuBar', 'none', 'ToolBar', 'none');

    % Create a button to select an image
    btnSelectImage = uicontrol('Style', 'pushbutton', 'String', 'Select Image', ...
        'Position', [20, 700, 100, 30], 'Callback', @selectImageCallback);

    % Create an axes to display the image
    ax = axes('Parent', fig, 'Units', 'pixels', 'Position', [150, 50, 400, 300]);

    % Create a text box to display the recognized text
    textBox = uicontrol('Style', 'edit', 'Max', 2, 'Min', 0, ...
        'Position', [20, 20, 860, 600], 'HorizontalAlignment', 'left', ...
        'FontSize', 10, 'BackgroundColor', 'white', 'Enable', 'inactive');

    % Store handles in the figure's UserData property
    handles.ax = ax;
    handles.textBox = textBox;
    guidata(fig, handles);

    % Callback function for the button
    function selectImageCallback(~, ~)
        handles = guidata(fig); % Retrieve handles

        [filename, pathname] = uigetfile({'*.jpg;*.png;*.bmp;*.tif', 'All Image Files'; '*.*', 'All Files'}, 'Select an Image');
        if isequal(filename, 0)
            return;
        end
        imgPath = fullfile(pathname, filename);
        img = imread(imgPath);
        imshow(img, 'Parent', handles.ax);

        % Convert the image to grayscale
        grayImg = rgb2gray(img);
        resizedImg = imresize(grayImg, [20, 20]);
        
        % Define the character set for mapping
        charSet = ['@', '#', '8', '&', 'o', ':', '*', '.', ' '];
        numChars = numel(charSet);
        
        % Normalize the grayscale image to map to characters
        normalizedImg = double(resizedImg) / 255;
        charIndices = round(normalizedImg * (numChars - 1)) + 1;
        
        % Map each pixel to a character
        charImg = charSet(charIndices);
        
        % Convert the character array to a string
        recognizedText = '';
        for i = 1:size(charImg, 1)
            recognizedText = [recognizedText, charImg(i,:), newline]; %#ok<AGROW>
        end
        
        disp(recognizedText);

        % Display the recognized text in the text box
        set(handles.textBox, 'String', recognizedText);
    end
end
