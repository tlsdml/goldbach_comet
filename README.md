![Goldbach's Comet](output/goldbach's_comet.png)

# Goldbach's Conjecture
It simply states that every even natural number greater than two can be written as the sum of two prime numbers.  
Originated from Goldbach's letter and Euler's reply in 1742, it has not been proven yet and remains as a conjecture. 
Some examples include 8 = 3 + 5, 12 = 5 + 7, 24 = 19 + 5.

## Weak Conjecture
There's also a weak version of Goldbach's conjecture, suggesting that every odd integer greater than five can be written as sum of three prime numbers.  This has been proven in 2013

## Goldbach's comet
Goldbach's Comet refers to a scatter plot of even natural numbers greater than two plotted against their corresponding number of ways that they can be written as the sum of two prime numbers.  
It has got its name because of the resembling image of a comet.  

## Sieve of Eratosthenes
An algorithm to find all prime numbers up until given limit.  
It's implemented in goldbach.py file as "find_primes" function.  

## Mod 3
Observing Goldbach's Comet, there appear to be two bands of scattered dots that form a comet-like shape.  
This can be explained reducing n modulo 3. While complete explanation involves complex formulas and theorems, intuitive explanation is that addition is well-defined operation in modular congruences.  


Dots in upper band with higher number of two prime pairs have n congruent to 0 mod 3. In contrast, data points in lower band with comparatively lower number of two prime pairs are congruent to either 1 or 2 in modular 3 congruence. It is important to understand that every prime number is congruent to either 1 or 2 when reduced by modulo 3, roughly distributed in half.  


Since addition is well defined, when expressing numbers n such that $n \equiv 0 \pmod{3}$, it can be split into two numbers p and q such that $p \equiv 1 \pmod{3}$ and $q \equiv 2 \pmod{3}$ or $p \equiv 2 \pmod{3}$ and $q \equiv 1 \pmod{3}$. As demonstrated in "preprocess" function in goldbach.py file as well, finding a prime pair follows a process of first going through prime numbers that are less than or equal to $(n/2)$. Then, we check if complement of those primes are also prime. So in this case, we're going through all primes that are congruent to 1 mod 3, which have complements that are congruent to 2 mod 3. Vice versa, find all primes congruent to 2 mod 3, which have complements that are congruent to 1 mod 3.  


However, when expressing numbers n such that $n \equiv 1 \pmod{3}$, possible ways to split it is $p \equiv 1 \pmod{3}$ and $q \equiv 0 \pmod{3}$ or $p \equiv 2 \pmod{3}$ and $q \equiv 2 \pmod{3}$. But $q \equiv 0 \pmod{3}$ implies that q is, by definition, not a prime number except for only one exception being q = 3. Similarly, when expressing numbers n such that $n \equiv 2 \pmod{3}$, they can be split into $p \equiv 1 \pmod{3}$ and $q \equiv 1 \pmod{3}$ or $p \equiv 2 \pmod{3}$ and $q \equiv 0 \pmod{3}$ or its vice versa. p or q being congruent to 0 automatically drops except for one case being exactly 3. Therefore, when calculating two prime pairs for numbers n such that $n \equiv 1 \pmod{3}$ and $n \equiv 2 \pmod{3}$, roughly half of the possible primes survive to possibly make a pair while numbers n such that $n \equiv 0 \pmod{3}$ don't rule out any prime numbers from making a pair with another prime number.  


This is the main reason behind two bands in the graph and numbers n, $n \equiv 0 \pmod{3}$, having approximately twice as many prime pairs than numbers that are congruent to 1 or 2 when mod 3.  

## Hardy-Littlewood's twin prime conjecture

Goldbach's Comet is also deeply connected to a conjecture by Hardy and Littlewood that tries to predict the number of ways an even number can be written as the sum of two prime numbers. It is known as Extended Goldbach's Conjecture and is very closely related to Hardy-Littlewood's twin prime conjecture. Twin prime conjecture is also 


I did not research much about Hardy-Littlewood's Conjecture for this project but it definitely seemed like an interesting conjecture to look at!

## Instructions

Install source code, you can change the given limit 'n' for Goldbach's Comet plot image in visuals.py file. I used 50,000, if it gets too big, it might take some time to run.

## Gen AI statement

I have used Gemini and Claude models to help me with brainstorming ideas, refining my explanations, pointing out flaws in my reasonings and understanding, syntax help with code, library references.

## Sources

I used [Wikipedia](https://en.wikipedia.org/wiki/Goldbach%27s_conjecture) page on Goldbach's Conjecture mainly. I also thought this [YouTube shorts](https://www.youtube.com/shorts/IGBrJj6mQh4) video helped me a lot in visualizing and understanding the problem. 
