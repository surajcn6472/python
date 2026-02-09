picture = [
    [0,0,0,1,0,0,0],
    [0,0,1,1,1,0,0],
    [0,1,1,1,1,1,0],
    [1,1,1,1,1,1,1],
    [0,0,0,1,0,0,0],
    [0,0,0,1,0,0,0]
]

# for row in picture:
#     for pixel in row:
#         if pixel == 1:
#             print("*", end="")  # This line will print the value of pixel without adding a newline character after it. The end="" argument in the print function specifies that the string to be printed should be followed by an empty string instead of the default newline character. This allows the pixels to be printed on the same line, creating a visual representation of the picture. If pixel is equal to 1, it will be printed, and if pixel is equal to 0, it will not be printed and the loop will continue to the next iteration without printing anything for that pixel.
#         else:
#             print(" ", end="")  # This line will print a space character for pixels that are equal to 0. The end="" argument in the print function allows the pixels to be printed on the same line, creating a visual representation of the picture. If pixel is equal to 0, a space will be printed, and if pixel is equal to 1, an asterisk will be printed. This way, the picture will be displayed correctly with spaces representing the pixels that are not part of the image and asterisks representing the pixels that are part of the image.
#     print("")  # This line will print a newline character after each row of the picture is

# fill = "*"
# empty = " "
# for row in picture:
#     for pixel in row:
#         if pixel:
#             print(fill, end="")
#         else:
#             print(empty, end="")
#     print("")
