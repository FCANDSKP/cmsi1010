# Lab 16: Pod Racing

In this lab we simulate a race between pods 

Functions are things we call, so Python gives us a type called Callable. 

We use a function in our class in order to take in the time and output the velocity. In the process we learn that functions can be written anonymously with the lambda keyword (ON THE FINAL)

For example, triple = lambda x: x*3

To calculate the distance we create the list of intervals by using a loop. For any given interval we use the formula ((v(t) + v(t+dt))/2)dt. We add this to the code and .append in order to get a list of each intervals by constantly adding to the list. 

Using Matplotlib we can create a visual representation of the race by plotting the trajectories of the pods over time. 

For the extra practice I do some vibecoding and have a valuable discussion about the use cases and the importance of an understanding of whats going on in the code (or at least finding a way to figure out whats going on) and to constantly clarify on what you want until you get a satisfactory product. 

Challenges: 1, 2, 3, extra