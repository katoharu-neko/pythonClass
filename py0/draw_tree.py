Python 3.7.0 (v3.7.0:1bf9cc5093, Jun 27 2018, 04:59:51) [MSC v.1914 64 bit (AMD64)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> #!/usr/bin/env python
>>> # -*-coding: utf-*-
>>> from turtle import *
>>> def tree(length):
	if length > 5:
		forward(length)
		right(20)
		tree(length-15)
		left(40)
		tree(length-15)
		right(20)
		backward(length)

		
>>> color("green")
>>> left(90)
>>> backward(150)
>>> tree(120)

input('type to exit')
>>> 
