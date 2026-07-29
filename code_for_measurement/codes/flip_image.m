% Define the directory where your images are stored
imageDir = 'G:\internship\images\cases\images-20240410T052348Z-001\images\DTE_Py\Mr0.0035';

% Read the last image
lastImage = imread(fullfile(imageDir, 'frame_000100.tiff'));

% Flip the last image horizontally
flippedImage = fliplr(lastImage);

% Create a directory to save the flipped images if it doesn't exist
outputDir = fullfile(imageDir, 'flipped_horizontal');
if ~exist(outputDir, 'dir')
    mkdir(outputDir);
end

% Save the flipped image
outputFilename = fullfile(outputDir, 'flipped_image.tiff');
imwrite(flippedImage, outputFilename);
disp(['Flipped image saved as ' outputFilename]);

% Display the original and flipped images with proper aspect ratio
figure;
subplot(1, 2, 1);
imshow(lastImage);
title('Original Image');
axis image; % Maintain aspect ratio

subplot(1, 2, 2);
imshow(flippedImage);
title('Flipped Horizontally');
axis image; % Maintain aspect ratio
