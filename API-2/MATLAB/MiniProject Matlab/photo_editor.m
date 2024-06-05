function varargout = photo_editor(varargin)
% PHOTO_EDITOR MATLAB code for photo_editor.fig
%      PHOTO_EDITOR, by itself, creates a new PHOTO_EDITOR or raises the existing
%      singleton*.
%
%      H = PHOTO_EDITOR returns the handle to a new PHOTO_EDITOR or the handle to
%      the existing singleton*.
%
%      PHOTO_EDITOR('CALLBACK',hObject,eventData,handles,...) calls the local
%      function named CALLBACK in PHOTO_EDITOR.M with the given input arguments.
%
%      PHOTO_EDITOR('Property','Value',...) creates a new PHOTO_EDITOR or raises the
%      existing singleton*.  Starting from the left, property value pairs are
%      applied to the GUI before photo_editor_OpeningFcn gets called.  An
%      unrecognized property name or invalid value makes property application
%      stop.  All inputs are passed to photo_editor_OpeningFcn via varargin.
%
%      *See GUI Options on GUIDE's Tools menu.  Choose "GUI allows only one
%      instance to run (singleton)".
%
% See also: GUIDE, GUIDATA, GUIHANDLES

% Edit the above text to modify the response to help photo_editor

% Last Modified by GUIDE v2.5 04-Jun-2024 15:04:32

% Begin initialization code - DO NOT EDIT
gui_Singleton = 1;
gui_State = struct('gui_Name',       mfilename, ...
                   'gui_Singleton',  gui_Singleton, ...
                   'gui_OpeningFcn', @photo_editor_OpeningFcn, ...
                   'gui_OutputFcn',  @photo_editor_OutputFcn, ...
                   'gui_LayoutFcn',  [] , ...
                   'gui_Callback',   []);
if nargin && ischar(varargin{1})
    gui_State.gui_Callback = str2func(varargin{1});
end

if nargout
    [varargout{1:nargout}] = gui_mainfcn(gui_State, varargin{:});
else
    gui_mainfcn(gui_State, varargin{:});
end
% End initialization code - DO NOT EDIT
global imageRotation blurLevel editedImageData originalImageData;
if isempty(imageRotation)
    imageRotation = 0;
end
if isempty(blurLevel)
    blurLevel = 0;
end
if isempty(originalImageData)
    originalImageData = [];
    editedImageData = [];
end

% --- Executes just before photo_editor is made visible.
function photo_editor_OpeningFcn(hObject, eventdata, handles, varargin)
% This function has no output args, see OutputFcn.
% hObject    handle to figure
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)
% varargin   command line arguments to photo_editor (see VARARGIN)

% Choose default command line output for photo_editor
handles.output = hObject;

% Update handles structure
guidata(hObject, handles);

% UIWAIT makes photo_editor wait for user response (see UIRESUME)
% uiwait(handles.figure1);
axes(handles.imageAxe);
imshow(magic(10));


% --- Outputs from this function are returned to the command line.
function varargout = photo_editor_OutputFcn(hObject, eventdata, handles) 
% varargout  cell array for returning output args (see VARARGOUT);
% hObject    handle to figure
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)

% Get default command line output from handles structure
varargout{1} = handles.output;


% --- Executes on slider movement.
function rotateSlider_Callback(hObject, eventdata, handles)
% hObject    handle to rotateSlider (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)

% Hints: get(hObject,'Value') returns position of slider
%        get(hObject,'Min') and get(hObject,'Max') to determine range of slider
value = get(hObject,'Value');
updateImageRotation(value);

% --- Executes during object creation, after setting all properties.
function rotateSlider_CreateFcn(hObject, eventdata, handles)
% hObject    handle to rotateSlider (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    empty - handles not created until after all CreateFcns called

% Hint: slider controls usually have a light gray background.
if isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor',[.9 .9 .9]);
end

% --- Executes on button press in selectImage.
function selectImage_Callback(hObject, eventdata, handles)
% hObject    handle to selectImage (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)
    [filename, path, filterindex] = uigetfile('*.png;*.jpg', 'Pick an Image to edit!');
    if filterindex == 1
        A = imread(fullfile(path, filename));
        setImageData(A);
    end
    


% --- Executes on button press in saveButton.
function saveButton_Callback(hObject, eventdata, handles)
% hObject    handle to saveButton (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)
    A = getImageData();
    [filename, path] = uiputfile({
        '*.png','PNG files (*.png)';
        '*.jpg','JPEG files (*.jpg)';
        '*.bmp','Bitmap files (*.bmp)';
        '*.tif','TIFF files (*.tif)'
    },'Save Image As');
    if ~isequal(filename,0) && ~isequal(path,0)
        disp('Saving image!')
        imwrite(A, fullfile(path, filename));
    end


% --- Executes on button press in resetButton.
function resetButton_Callback(hObject, eventdata, handles)
% hObject    handle to resetButton (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)
    selectedOption = questdlg(...
        'Voulez-vous annuler vos modifications?',...
        'Reset les modifications',...
        'Oui', 'No'...
    );
    if strcmp(selectedOption, 'Oui')
        resetImageData();
    end


% --- Executes on button press in flipHorizButton.
function flipHorizButton_Callback(hObject, eventdata, handles)
% hObject    handle to flipHorizButton (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)
    A = getImageData();
    A = A(:, end:-1:1, :);
    updateImageData(A);


% --- Executes on button press in flipVerticalButton.
function flipVerticalButton_Callback(hObject, eventdata, handles)
% hObject    handle to flipVerticalButton (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)
    A = getImageData();
    A = A(end:-1:1, :, :);
    updateImageData(A);


% --- Executes on button press in rotateLeftButton.
function rotateLeftButton_Callback(hObject, eventdata, handles)
% hObject    handle to rotateLeftButton (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)
    A = getImageData();
    A = rot90(A);
    updateImageData(A);


% --- Executes on button press in rotateRightButton.
function rotateRightButton_Callback(hObject, eventdata, handles)
% hObject    handle to rotateRightButton (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)
    A = getImageData();
    A = rot90(A, -1);
    updateImageData(A);

% --- Executes on button press in grayFilterButton.
function grayFilterButton_Callback(hObject, eventdata, handles)
% hObject    handle to grayFilterButton (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)
    A = getImageData();
    A = rgb2gray(A);
    updateImageData(cat(3, A, A, A));


% --- Executes on button press in seuillageFilterButton.
function seuillageFilterButton_Callback(hObject, eventdata, handles)
% hObject    handle to seuillageFilterButton (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)
    A = getImageData();
    A = rgb2gray(A);
    moyenne = mean(A(:));
    A(A < moyenne) = 0;
    A(A >= moyenne) = 255;
    updateImageData(cat(3, A, A, A));


% --- Executes on button press in medianFilterButton.
function medianFilterButton_Callback(hObject, eventdata, handles)
% hObject    handle to medianFilterButton (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)
    A = getImageData();
    A = rgb2gray(A);
    B = zeros(size(A)+2);
    B(2:end-1, 2:end-1) = A;
    for i = 1:size(A, 1)
        for j = 1:size(A, 2)
            squareVals = B(i:i+2, j:j+2);
            A(i, j) = median(squareVals(:));
        end
    end
    updateImageData(cat(3, A, A, A));


% --- Executes on button press in moyenFilterButton.
function moyenFilterButton_Callback(hObject, eventdata, handles)
% hObject    handle to moyenFilterButton (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)
    A = getImageData();
    A = rgb2gray(A);
    B = zeros(size(A)+2);
    B(2:end-1, 2:end-1) = A;
    for i = 1:size(A, 1)
        for j = 1:size(A, 2)
            squareVals = B(i:i+2, j:j+2);
            A(i, j) = mean(squareVals(:));
        end
    end
    updateImageData(cat(3, A, A, A));


% --- Executes on button press in contrastFilterButton.
function contrastFilterButton_Callback(hObject, eventdata, handles)
% hObject    handle to contrastFilterButton (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)
    A = getImageData();
    A = rgb2gray(A);
    maxA = max(A(:));
    minA = min(A(:));
    A = (A - minA) / (maxA - minA) * 255;
    updateImageData(cat(3, A, A, A));


function blurFeild_Callback(hObject, eventdata, handles)
% hObject    handle to blurFeild (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)

% Hints: get(hObject,'String') returns contents of blurFeild as text
%        str2double(get(hObject,'String')) returns contents of blurFeild as a double
    value = str2num(get(hObject,'String'));
    if isempty(value) || value < 0 || value ~= round(value) || value > 100
        set(hObject, 'String', '0');
        value = 0;
    else
        set(hObject, 'String', num2str(value));
    end
    updateBlurLevel(value);


% --- Executes during object creation, after setting all properties.
function blurFeild_CreateFcn(hObject, eventdata, handles)
% hObject    handle to blurFeild (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    empty - handles not created until after all CreateFcns called

% Hint: edit controls usually have a white background on Windows.
%       See ISPC and COMPUTER.
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end


function [A] = getImageData()
    % ensureGlobalsExists();
    global editedImageData;
    A = editedImageData;

function setImageData(A)
    % ensureGlobalsExists();
    global originalImageData;
    originalImageData = A;
    updateImageData(A);
    
function updateImageData(A)
    % ensureGlobalsExists();
    global imageRotation editedImageData blurLevel;
    editedImageData = A;
    outputImage = imrotate(editedImageData, imageRotation);
    if blurLevel > 0
        outputImage = blur_image(outputImage, 2*blurLevel + 1);
    end
    imshow(squarafy(outputImage));

function resetImageData()
    % ensureGlobalsExists();
    global originalImageData;
    updateImageData(originalImageData);

function updateImageRotation(deg)
    % ensureGlobalsExists();
    global imageRotation;
    imageRotation = deg;
    updateImageData(getImageData());

function updateBlurLevel(level)
    % ensureGlobalsExists();
    global blurLevel;
    blurLevel = level;
    updateImageData(getImageData());

function A = squarafy(A)
    [rows, cols, ~] = size(A);
    if rows > cols
        A = A(:, :, 1:3);
        A = cat(2, zeros(rows, (rows-cols)/2, 3), A, zeros(rows, (rows-cols)/2, 3));
    elseif cols > rows
        A = A(:, :, 1:3);
        A = cat(1, zeros((cols-rows)/2, cols, 3), A, zeros((cols-rows)/2, cols, 3));
    end
    A = uint8(A);
