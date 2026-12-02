import streamlit as st

st.set_page_config(page_title="Genesis Cinema", page_icon="🎥", layout="centered")

def ticketgen(mess):
        mess = int(mess)
        if mess < 3:
                st.write("Congratulations young one your ticket is free")
        elif mess < 12:
                st.write("Your ticket costs only $10")
        elif mess < 18:
                st.write("Your ticket costs only $15")
        elif mess < 30:
                st.write("Your ticket costs only $20")
        elif mess < 85:
                st.write("Your ticket costs only $25")
        elif mess <= 101:
                st.write("Your ticket costs only $10")
        else:
                st.write("Kindly enter a valid age")
                
def comp_calc(x,y):
    boy = x*y
    return boy

unavailable = (2026-11-28,2026-11-29,2026-11-30,2026-12-1,2026-12-3,2026-12-5,2026-12-6)


# st.title("Welcome to Genesis Cinema")
open = st.markdown("<h1 style='text-align: center;'>Welcome to Genesis Cinema</h1>",unsafe_allow_html=True)
st.write("...we add that additional bit of reality to films")
prompt = st.markdown("## We'll be showing a bunch of sci-fi shows today!")

# st.markdown("<div style= "width: 100%;, height: fit-content; display; flex;, justify-content: space-between;" ><div style= "height: 80%, width: 30%, background-position: center;, background-size: cover;, background-repeat: no-repeat;, background-image: url(./Hulk.jpg);"></div>  </div>",unsafe_allow_html=True)

pic1,pic2,pic3 = st.columns(3)

with pic1:
        st.markdown("<h5 style='text-align: center;'>The Incredible Hulk</h5>",unsafe_allow_html=True)
        st.image("hulk.jpg")

with pic2:
        st.markdown("<h5 style='text-align: center;'>Family Guy:Ta-Da</h5>",unsafe_allow_html=True)
        st.image("famg.jpg")

with pic3:
        st.markdown("<h5 style='text-align: center;'>Story of a Spade</h5>",unsafe_allow_html=True)
        st.image("spade.jpg")

opt = st.radio("Do you wish to get a ticket", options=("Yep", "Nahh", "Make a reservation"))

if opt == "Yep":
        boy = st.text_input("Are you alone or with company?")

        if boy.lower() == "alone":
            message = st.text_input("Enter your age to the cost of your ticket:")
            check = int(message)
            result = ticketgen(check)

        elif boy.lower() == "company":
               message2 = st.text_input("Are you all above 12?",placeholder="Enter Yes or No")

               if message2 == "Yes":
                      info = st.text_input("Enter your total number?")
                      mess2_fin = comp_calc(int(info),9)
                      st.write(f"Y'alls ticket sum is ${mess2_fin}")

               elif message2 == "No":
                      info = st.text_input("Enter your total number?")
                      mess3_fin = comp_calc(int(info),4)
                      st.write(f"Y'alls ticket sum is ${mess3_fin}")
                
               else:
                    st.warning("Please Enter a Valid Option")
        else:
            st.warning("Please Enter a Valid Choice")

elif opt == "Nahh":
        st.write("Thank you, have a nice freakin' day")
        st.markdown("> What were you even doing here?")
        # break

elif opt == "Make a reservation":
        que = st.date_input("On which date do you wish to see a movie",min_value="today")
        if que != unavailable:
        
           st.write("Kindly fill in the following")

           with st.form("Reserve Form", clear_on_submit=False):
                col1,col2=st.columns(2)
                l_name  =col1.text_input("Last Name")
                f_name =col2.text_input("First Name")
                col3,col4,col8 = st.columns(3)
                em = col3.text_input("Email Address")
                tr = col4.radio("Do you have any sort of PTSD",options=("Yes","No"))
                if tr == "Yes":
                        ch = col8.text_input("If yes, please state Trigger(s):")
                        
                col5,col6,col7 = st.columns(3)
                gen = col5.multiselect("Pick a gnere(s) of intrest",options=("Action","Sci-Fi","Fiction","Non_Fiction"))
                ven = col6.date_input("Enter your date of birth", width=220)
                rt = col7.text_area("Feedback/Recomendations",width=200, height=60)
                s_state = st.form_submit_button("Submit")
        
           if s_state:
                details_confirm = st.success(f"Details form filled succesfully {l_name} {f_name}")

        elif que is unavailable:
               st.markdown("Seats have already been booked for this day")



else:
        st.warning("PLEASE SELECT A VALID OPTION")

    # print(s_state)