print ("This code computes the equation of the tangent line to a polynomial function at a given point")
degree = int(input("Enter the degree of your polynomial: "))
inputvalue = float(input("Enter the point which the tangent line will pass through: "))

coeffecients = []

for i in range (degree+1):
    coeffecient = float(input(f"What is the coeffecient of x^{degree-i}: "))
    coeffecients.append(coeffecient)

def evaluatepolynomial(coeffecients, degree, inputvalue):
    if degree<0:
        print ("")
        print ("A polynomial has to have a positive degree! error")
        return None
    outputvalue = 0
    for t in range(degree+1):
        outputvalue = outputvalue + (coeffecients[t]*(inputvalue**(degree-t)))
    return outputvalue
    
def evaluatepolynomialderivative(coeffecients, degree, inputvalue):
    if degree<0:
        return None
    outputderivativevalue = 0
    for d in range(degree):
        oldpower = degree-d
        outputderivativevalue = outputderivativevalue + (coeffecients[d]*oldpower)*(inputvalue**(oldpower-1))
    return outputderivativevalue

polynomialevaluated = evaluatepolynomial(coeffecients, degree, inputvalue)
polynomialderivativeevaluated = evaluatepolynomialderivative(coeffecients, degree, inputvalue)

print ("")
print (f"at x = {inputvalue}")
print (f"The polynomial evaluated is: {polynomialevaluated} ")
print (f"The slope of the tangegnt line is: {polynomialderivativeevaluated}")
print (f"The equation of the tangent line is: {polynomialderivativeevaluated}(x - {inputvalue}) + {polynomialevaluated}")