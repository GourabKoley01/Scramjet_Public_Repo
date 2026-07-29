% Read the image
im = imread('G:\internship\images\DhDm-20240412T135332Z-001\DhDm\DFI_dh\Mr0.0030\frame_000100_x200_sRGB_median_corrected_50_1.100000.tiff');

% Display the image
figure;
imshow(im);

% Display the coordinates as you move the mouse cursor over the image
set(gcf, 'WindowButtonMotionFcn', @mouseMove);

function mouseMove(object, eventdata)
    C = get(gca, 'CurrentPoint');
    title(gca, ['(X, Y) = (', num2str(C(1,1)), ', ', num2str(C(1,2)), ')']);
end
