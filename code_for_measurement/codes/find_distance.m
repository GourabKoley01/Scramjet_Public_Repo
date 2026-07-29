% Read the image
im = imread('G:\internship\images\DhDm-20240412T135332Z-001\DhDm\DTE_py\Mr0.002\frame_000100_x200_sRGB_median_corrected_50_1.100000.tiff');

% Display the image
figure;
imshow(im);
hold on; % Keep the image on the plot

% Ask for the coordinates of the two points
x1 = 1789;
y1 = 292.75;
x2 = x1;
y2 = 223.75;

% Draw a white line between the two points
line([x1, x2], [y1, y2], 'Color', 'w', 'LineWidth', 2);

% Calculate the distance between the two points
distance = sqrt((x1-x2)^2 + (y1-y2)^2);

% Display the distance
disp(['Distance: ' num2str(distance)]);

x3 = x1; 
x4 = 2347;
line([x3, x4], [y1, y1], 'Color', 'r', 'LineWidth', 2);

x3 = x4; 
y3 = y1;
y4 = 161.5;
distance = sqrt((y3-y4)^2);
line([x3, x4], [y3, y4], 'Color', 'g', 'LineWidth', 2);
disp(['Distance: ', num2str(distance)]);

% Specify the path where you want to save the image
output_path = 'G:\internship\images\DhDm-20240412T135332Z-001\DhDm\DTE_py\Mr0.002\measured.tiff'; % replace with your desired path

% Save the figure as an image
saveas(gcf, output_path);
