![Goldbach's Comet](output/goldbach's\_comet.png)

# Goldbach's Conjecture
It simply states that every even natural number greater than two can be written as the sum of two prime numbers.  
Originated from Goldbach's letter and Euler's reply in 1742, it has not been proven yet and remains as one of the most famous unsolved conjecture. 

## Weak Conjecture
There's also a weak version of Goldbach's conjecture, suggesting that every odd integer greater than five can be written as sum of three prime numbers.  This has been proven in 2013

## Goldbach's comet
Goldbach's Comet refers to a scatter plot of even natural numbers greater than two plotted against their corresponding number of ways that they can be written as the sum of two prime numbers.  
It has got its name because of the resembling image of a comet.  

## Sieve of Eratosthenes
An algorithm to find all prime numbers up until given limit.  
It's implemented in goldbach.py file as "find_primes" function.  

## Mod 3
Observing Goldbach's Comet, there exists two bands of scattered dots that form a comet-like shape.  
This can be explained with modular congruence 3 operation on n. While complete explanation involves complex formulas and theorems, intuitive explanation is addition being well-defined operation in modular congruences.  
Dots in upper band with higher number of ways that each n can be written as the sum of two prime numbers have n congruent to 0 mod 3.  
In contrast, data points in lower band with comparatively lower number of ways are congruent to 1 or 2 in modular 3 congruence.  
Since addition is well defined, when expressing numbers that have remainder of zero mod 3, it can split into two numbers which have 1
