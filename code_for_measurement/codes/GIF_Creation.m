% Define the directory where your images are stored
imageDir = 'G:\internship\images\Mat-20240409T120121Z-001\Mat';

% Define the output GIF filename
outputGIF = 'output.gif';

% Create a cell array to store the image data
imageData = cell(1, 10);% Define the directory where your images are stored
imageDir = 'G:\internship\images\Mat-20240409T120121Z-001\Mat';

% Define the output GIF filename
outputGIF = 'output.gif';

% Create a cell array to store the image data
imageData = cell(1, 10);

% Read each image and store its data
for i = 1:10
    % Construct the filename for the current image
    filename = sprintf('frame_%06d.tiff', i);
    imagePath = fullfile(imageDir, filename);
    
    % Read the image
    imageData{i} = imread(imagePath);
end

% Write the images to a GIF file
for i = 1:10
    % Write each image to the GIF file
    if i == 1
        % For the first image, create the GIF file
        imwrite(imageData{i}, outputGIF, 'gif', 'Loopcount', inf, 'DelayTime', 0.2);
    else
        % For subsequent images, append to the existing GIF file
        imwrite(imageData{i}, outputGIF, 'gif', 'WriteMode', 'append', 'DelayTime', 0.2);
    end
end

disp(['GIF created: ' outputGIF]);


% Read each image and store its data
for i = 1:10
    % Construct the filename for the current image
    filename = sprintf('frame_%06d.tiff', i);
    imagePath = fullfile(imageDir, filename);
    
    % Read the image
    imageData{i} = imread(imagePath);
end

% Write the images to a GIF file
for i = 1:10
    % Write each image to the GIF file
    if i == 1
        % For the first image, create the GIF file
        imwrite(imageData{i}, outputGIF, 'gif', 'Loopcount', inf, 'DelayTime', 0.2);
    else
        % For subsequent images, append to the existing GIF file
        imwrite(imageData{i}, outputGIF, 'gif', 'WriteMode', 'append', 'DelayTime', 0.2);
    end
end

disp(['GIF created: ' outputGIF]);
