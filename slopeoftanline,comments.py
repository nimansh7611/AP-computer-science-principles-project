#basic information about the program is displayed
#there are instructions for the user to input data (the degree of the polynomial and the input value : point where the tangent line passes through)
print ("This code computes the equation of the tangent line to a polynomial function which is  at a given point")
degree = int(input("Enter the degree of your polynomial: "))
inputvalue = float(input("Enter the point which the tangent line will pass through: "))

#the list of coeffecients is declared
coeffecients = []

#the user is asked to input the coeffecient for each degree for the polynomial, which is then added to the coeffecients list. 
for i in range(degree+1):
    coeffecient = float(input(f"What is the coeffecient of x^{degree-i}: "))
    coeffecients.append(coeffecient)

#the procedure "evaluatepolynomial" is defined
#uses three paramters (the coeffecients list, the degree of the polynomial and the point where the tan line passes through)
#this procedure returns the value of the polynomial evaluated at the specific inoput value
#includes sequencing, selection (if statement which determines if the degree of polynomial is valid) and iteration (for loop, which iterates degree+1 times)
def evaluatepolynomial(coeffecients, degree, inputvalue):
    if degree<0:
        print ("")
        print ("A polynomial must have a degree that is a whole number ≥ 0. ERROR")
        return None
    outputvalue = 0
    for t in range(degree+1):
        outputvalue = outputvalue + (coeffecients[t]*(inputvalue**(degree-t)))
    return outputvalue
    
#the procedure "evaluatepolynomialderivative" is defined
#uses the same three parameters - (the coeffecients list, the degree of the polynomial and the point where the tangent line passes through)
#this procedure returns the value of the derivative of the polynomial evaluated at the specific point where the tangent line passes through
#includes sequencing, selection (if statement which dosent output if it isn't a polynomial) and iteration (for loop, which iternated degree times (since the constant term's derivative is always 0))   
def evaluatepolynomialderivative(coeffecients, degree, inputvalue):
    if degree<0:
        return None
    outputderivativevalue = 0
    for d in range(degree):
        oldpower = degree-d
        outputderivativevalue = outputderivativevalue + (coeffecients[d]*oldpower)*(inputvalue**(oldpower-1))
    return outputderivativevalue

#both the procedures are called, so that the values are stored in a variable which can then be used to display the final answer
polynomialevaluated = evaluatepolynomial(coeffecients, degree, inputvalue)
polynomialderivativeevaluated = evaluatepolynomialderivative(coeffecients, degree, inputvalue)

#outputs all the information, and the equation of the tangent line which incorporates all the calculated data
print ("")
print (f"at x = {inputvalue}")
print (f"The polynomial evaluated is: {polynomialevaluated} ")
print (f"The slope of the tangegnt line is: {polynomialderivativeevaluated}")
print (f"The equation of the tangent line is y = {polynomialderivativeevaluated}(x - {inputvalue}) + {polynomialevaluated}")