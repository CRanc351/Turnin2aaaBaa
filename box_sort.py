# Author: Cullen Rance
# GitHub username: CRanc351
# Date: 10-25-2025
# Description: Takes measurements of a given box, calculates volume and sorts them in a list. Then takes new additions
# to the list and sorts them relative to the old list.
class Box:
    """
    Input:A box with some givens length, width, and height.
    """
    def __init__(self, length, width, height):
        """
        Initializes a Box with the given length, width, and height.

        :param length: The length of the box.
        :param width: The width of the box.
        :param height: The height of the box.
        """
        self._length = length
        self._width = width
        self._height = height

    def volume(self):
        """
        Calculates and returns the volume of the box.

        :return: The volume (calculated from length * width * height).
        """
        return self._length * self._width * self._height

    def get_length(self):
        """
        Returns length.
        """
        return self._length

    def get_width(self):
        """
        Returns width.
        """
        return self._width

    def get_height(self):
        """
        Returns height.
        """
        return self._height

def box_sort(box_list):
        """
        Sorts the given box list in descending order based on calculated volumes.

        :param box_list: The list of box objects to be sorted (not yet volumes importantly).
        :returns: A mutable list of box objects, modified by the insertion sort method.
        """
        # Python usually beginning at index 0, so the second element is the first one unsorted which
        # ( is index 1)
        for i in range(1, len(box_list)):
            # The unsorted element we need to insert in the sorted sublist.
            current_box = box_list[i]
            # This is whatever box dimensions are selected from our list which then goes through our range before being
            # sorted.

            # Calculate volume of current box by using our earlier defined method and using the dimensions from
            # current_box
            current_volume = current_box.volume()

            # Start scanning backward from the element just before the current one. This helps set us up nicely for
            # insertion. This allows us to put a new element in without having to re-sort the entire thing.
            j = i - 1

            # Shifts elements with smaller volume, hence the less than sign, to the right to make way for the
            # current_box.
            while j >= 0 and box_list[j].volume() < current_volume:
                box_list[j + 1] = box_list[j]
                j -= 1
            # Insert the current_box into the correct position, which is the spot
            # created by the shifting in the while loop, and we're done.
            box_list[j + 1] = current_box