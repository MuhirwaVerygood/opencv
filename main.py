import cv2

import utils.transport
import utils.session
# Load the image
img = cv2.imread('assignment-001-given.jpg')

# Overlay text
overlay_text = 'RAH972U'
font_type = cv2.FONT_HERSHEY_SIMPLEX
font_size = 2
font_thick = 5
txt_color = (0, 255, 0)  # Green text color
box_color = (0, 0, 0)    # Black box background
transparency = 0.5     # Transparency of the background box
padding_space = 120

# Get image dimensions
img_h, img_w, _ = img.shape

# Calculate text dimensions and position
text_dims, baseline = cv2.getTextSize(overlay_text, font_type, font_size, font_thick)
text_w, text_h = text_dims
text_pos_x = img_w - text_w - padding_space
text_pos_y = text_h + padding_space

# Draw the background rectangle for the text
padding = 10
box_start_x = text_pos_x - padding
box_start_y = text_pos_y - text_h - padding
box_end_x = text_pos_x + text_w + padding
box_end_y = text_pos_y + baseline + padding

# Create a temporary overlay to blend the background rectangle
temp_image = img.copy()
cv2.rectangle(temp_image, (box_start_x, box_start_y), (box_end_x, box_end_y), box_color, -1)
cv2.addWeighted(temp_image, transparency, img, 1 - transparency, 0, img)

# Add the text on top of the background
cv2.putText(img, overlay_text, (text_pos_x, text_pos_y), font_type, font_size, txt_color, font_thick)

# Rectangle coordinates adjustment (add 4 cm to x and 2 pixels to y)
dpi = 96  # Default DPI
cm_to_pixels = int((4 / 2.54) * dpi)  # 4 cm converted to pixels

# Original rectangle coordinates
rect_start = (110, 190)  # Top-left corner of the rectangle
rect_end = (990, 930)    # Bottom-right corner of the rectangle

# Adjusted rectangle coordinates
adjusted_rect_start = (rect_start[0] + cm_to_pixels, rect_start[1] + 2)
adjusted_rect_end = rect_end  # Keep the bottom-right corner unchanged

# Draw the green rectangle on the image
rect_color = (0, 255, 0)  # Green rectangle color
line_thickness = 10
cv2.rectangle(img, adjusted_rect_start, adjusted_rect_end, rect_color, line_thickness)

# Display the image and save the result
cv2.imshow('New Image', img)
cv2.waitKey(0)
cv2.imwrite('assignment-001-result-generated.jpg', img)
cv2.destroyAllWindows()
