% Read the image
im = imread('G:\internship\images\crop_to_be\frame_000100.tiff');

% Display the image
figure;
imshow(im);
title('Original Image');

% Ask for the coordinates of the rectangle for cropping
x1 = input('Enter the x-coordinate of the top left corner: ');
y1 = input('Enter the y-coordinate of the top left corner: ');
x2 = input('Enter the x-coordinate of the bottom right corner: ');
y2 = input('Enter the y-coordinate of the bottom right corner: ');

% Define the rectangle for cropping
% rect is a four-element vector with the form [xmin ymin width height]
rect = [x1 y1 x2-x1 y2-y1];

% Crop the image
cropped_im = imcrop(im, rect);

% Save the cropped image
imwrite(cropped_im, 'cropped_image.tiff');

% Display the cropped image
figure;
imshow(cropped_im);
title('Cropped Image');

% Display the coordinates as you move the mouse cursor over the image
set(gcf, 'WindowButtonMotionFcn', @mouseMove);

function mouseMove(object, eventdata)
    C = get(gca, 'CurrentPoint');
    x = round(C(1,1));
    y = round(C(1,2));
    if x > 0 && y > 0 && x <= size(im,2) && y <= size(im,1)
        pixelValue = im(y, x);
        title(gca, ['(X, Y) = (', num2str(x), ', ', num2str(y), '), Pixel Value = ', num2str(pixelValue)]);
    end
end
