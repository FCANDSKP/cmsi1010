# Lab 17: Farmers Markets

The 4 methods to get data into a program are:
    1. In the Petting Zoo lab, we used the input function to prompt a user for data.
    2. In the Tower of Hanoi lab, we used command line arguments (through sys.argv).
    3. In the Carmen Sandiego lab, we hardcoded data in a Python dictionary.
    4. (Current) In the Farmers Market lab, we read data from a file

We can use import csv to read a csv file in python. The csv.reader parses the comma-separated lines into lists

We then program some things to answer some questions about our data.

At this point we now should get used to comprehensions, writing out certain code in one line instead of multiple lines. 

We use matplotlib to create a histogram, giving us a visual when running the code. Remember how to call a function.

We take advantage of the third party library "Pandas" to make working with structured data easier. This needs to be "pip install"ed

The object we got from reading in the CSV file is a data frame—a powerful data structure for working with tabular data—and that the .value_counts() method is a convenient way to get the frequency of unique values in a column and can be directly sent to Matplotlib via its .plot() method.

Challenges: 2