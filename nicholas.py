import pandas as pd
import numpy as np

#cities = ['stockholm', 'paris', 'london', 'berlin', 'madrid']
#for city in cities:
 #  print(city) 

import streamlit as st
st.title("Hello Arion Troops!")

st.header("we've been on this journey together for four months now.")
st.subheader(" I'm so proud of you guys!")
st.text("keep pushing forward and never give up!")
st.markdown("### we have only 9 superskills to go!")
st.markdown("#### Let's finish strong!")
st.success("The finish line is just a step ahead!")
st.info("Remember to take breaks and stay hydrated.")
st.warning("Don't forget to make progress on your platform everyday and do your checkpoints!")
st.error("If you encounter any issues, please reach out for help.")
st.balloons()
st.snow()
exp = ZeroDivisionError("This is a zero division error example.")
st.exception(exp)

# use an image in streamlit
from PIL import Image
img = Image.open("C:/Users/AJAYI NICHOLAS/Desktop/vscode intro/1751549469502.jpg")
st.image(img, caption= "My favourite model", width=300)

if st.checkbox("Show/Hide"):

	# display the text if the checkbox returns True value
	st.text("Showing the widget")
	
# first argument is the title of the radio button
# second argument is the options for the radio button

status = st.radio("Select Gender: ", ('Male', 'Female'))

# conditional statement to print
# Male if male is selected else print female
# show the result using the success function

if (status == 'Male'):
	st.success("Male")
else:
	st.success("Female")
	
    # first argument takes the titleof the selectionbox
# second argument takes options :

hobby = st.selectbox("Hobbies: ",['swimming', 'Cooking', 'Singing'])

# print the selected hobby :

st.write("My hobby is: ", hobby)

hobbies = st.multiselect("Hobbies: ",['swimming', 'Cooking', 'Singing'])

st.write("You selected", len(hobbies), 'hobbies')

st.button("Click me for no reason")

if(st.button("About")):
	st.text("Welcome To My World!!!")
	
# save the input text in the variable 'name'
#first argument shows the title of the text input box
#second argument displays a default text inside the text input area:
	
name = st.text_input("Enter Your name", "Type Here...")

#display the name when the submit button is clicked
#title() is used to get the input text string 
if(st.button('Submit')):
	result = name.title()
	st.success(result)
	
# first argument takes the title of the slider
# second argument takes the starting of the slider
# last argument takes the end number
level = st.slider("Select the level", 1, 5)

# print the level
# format() is used to print value of a variable at a specific position
st.text('Selected: {}'.format(level))

