% Define the directory where your images are stored
imageDir = 'G:\internship\images\Mat-20240409T120121Z-001\Mat';

% Define the number of images
numImages = 10;

% Initialize sum of images
sumImage = zeros(size(imread(fullfile(imageDir, 'frame_000001.tiff'))), 'double');

% Loop through each image and sum them up
for i = 1:numImages
    % Load the image
    filename = sprintf('frame_%06d.tiff', i);
    imagePath = fullfile(imageDir, filename);
    currentImage = double(imread(imagePath));
    
    % Add the current image to the sum
    sumImage = sumImage + currentImage;
end

% Calculate the average image
averageImage = sumImage / numImages;

% Display the average image
imshow(uint8(averageImage));
title('Average Image');

% Save the average image
averageImagePath = fullfile(imageDir, 'average_image.tiff');
imwrite(uint8(averageImage), averageImagePath);
disp(['Average image saved as ' averageImagePath]);

% Flip the average image vertically
flippedVertically = flipud(averageImage);

% Flip the average image horizontally
flippedHorizontally = fliplr(averageImage);

% Display the original average image and the flipped images for comparison
figure;
subplot(1, 3, 1);
imshow(uint8(averageImage));
title('Original Average Image');

subplot(1, 3, 2);
imshow(uint8(flippedVertically));
title('Flipped Vertically');

subplot(1, 3, 3);
imshow(uint8(flippedHorizontally));
title('Flipped Horizontally');
