import cv2

image = cv2.imread("image0.2.png")

# Check if the image was successfully loaded
if image is None:
    print("Error: Could not open or find the image.")
else:
    # Resize the image
    image = cv2.resize(image, (500, 500))
    
    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Apply Gaussian blur
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    
    # Detect edges
    edges = cv2.Canny(blur, 50, 150)
    cv2.imshow("Edes", edges)
    cv2.waitKey(0)

    # Find contours
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Calculate total contour area
    total_area = 0
    filtered_contours = 0

    for cnt in contours:
        area = cv2.contourArea(cnt)
        total_area += area
        filtered_contours += 1

    # Decision logic based on total area
    num_contours = len(contours)
    if total_area > 5000 or num_contours > 40:
        status = "UNCLEAN AREA"
        color = (0, 0, 255)
    else:
        status = "CLEAN AREA"
        color = (0, 255, 0)

    # Display result on the image
    cv2.putText(image, status, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    # Show the result
    cv2.imshow("Result", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
