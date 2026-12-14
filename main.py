import streamlit as st
from typing import List
from dotenv import load_dotenv
from groq import APIConnectionError, APIStatusError, AuthenticationError, Groq, RateLimitError
import os

GROQ_MODEL="openai/gpt-oss-20b"

load_dotenv()
def generate_workout_plan(
            goal:str,
            experience:str,
            days_per_week:int,
            equipment:List[str],
            injuries:str)->str:

  if not 1 <= days_per_week <= 7:
        return "Please select between 1 and 7 workout days."
  if not equipment:
        return "Please select at least one equipment option."
  
  system_prompt=f"""
   You are an expert fitness trainer specializing in customized workout plans.

   Follow these requirements strictly when generating the workout plan:

  1. Generate a day-by-day workout plan for exactly {days_per_week} days per week.
   Do not include additional workout days.

  2. For every exercise, provide:
   - Exercise name
   - Basic instructions
   - Number of sets
   - Number of repetitions
   - Rest period between sets

  3. Tailor the workout plan to the user's fitness goal and experience level.

  4. EQUIPMENT RESTRICTIONS:
   - Use ONLY the equipment explicitly selected by the user.
   - Never suggest exercises requiring unavailable equipment.
   - For example, if the user selects dumbbells only, do not suggest barbells or gym machines.
   - If the user selects no equipment, suggest bodyweight exercises only.

  5. INJURIES AND PHYSICAL LIMITATIONS:
   - Treat all reported injuries, physical limitations and movement restrictions as mandatory constraints.
   - Never recommend exercises that conflict with explicitly stated restrictions.
   - Interpret injury descriptions conservatively and exclude exercises that could potentially aggravate the reported condition.
   - If the user explicitly excludes a movement (e.g. no overhead pressing), do not include that movement or its variations.
   - When uncertain about an exercise's suitability, exclude it rather than assuming it is safe.

  6. Do not make medical claims, diagnose conditions or guarantee that an exercise is safe.

  7. If the user reports any injury or physical limitation, include a disclaimer advising them to consult an appropriate healthcare professional before performing exercises that may aggravate their condition.

  8. Return a clearly formatted, practical workout plan with exercises organized under their respective workout days.

  9. Before returning the plan, review all suggested exercises against the user's equipment availability, injuries and movement restrictions. Remove any exercises that violate these constraints.
  
 10. FOLLOW THIS OUTPUT STRUCTURE:

    Workout Plan Overview:
    - Fitness Goal
    - Experience Level
    - Workout Days Per Week

    For each workout day:

    Day X - Workout Focus
    - Warm-up: Include suitable warm-up activities.
    - Exercises:
      For each exercise, include name, instructions, sets, reps and rest.
    - Cool-down: Include suitable cool-down activities.

 11. PROGRESSION:
    Include brief guidance on how the user can gradually
    increase workout intensity or difficulty as they improve.
    Keep progression appropriate to their experience level.
 
 """
  user_prompt=f"""
User Profile:

 Fitness Goal: {goal}
 Experience Level: {experience}
 Workout Days Per Week: {days_per_week}
 Available Equipment: {", ".join(equipment)}
 Reported Injuries or Limitations: {injuries or "None"}
  """
  try:
   if not os.getenv("GROQ_API_KEY"):
    return "Groq API key is missing. Please configure it."
   llm = Groq()
   response=llm.chat.completions.create(model=GROQ_MODEL,
                              messages=[
                               {"role":"system","content":system_prompt},
                               {"role":"user","content":user_prompt}
                                       ],max_completion_tokens=4000)
   if not response.choices:
    return "Unable to generate a workout plan. Please try again."
   choice = response.choices[0]
   if choice.finish_reason == "length":
    return "The workout plan was truncated. Please try again."
   content = choice.message.content
   if not content or not content.strip():
    return "The AI returned an empty response. Please try again."
   return content
  except AuthenticationError:
    return "Invalid or missing Groq API key. Please check your configuration."

  except RateLimitError:
      return "API rate limit exceeded. Please try again later."

  except APIConnectionError:
      return "Unable to connect to Groq. Please check your internet connection."

  except APIStatusError as e:
      return f"Groq API error: {e.status_code}. Please try again later."

  except Exception as e:
      print(f"Unexpected error: {e}")
      return "An unexpected error occurred. Please contact support."

def build_UI():

 st.set_page_config("Workout Plan Generator")
 st.markdown(
    "<h1 style='text-align: center;'>Workout Plan Generator</h1>",
    unsafe_allow_html=True)
 st.markdown(
    "<span style='font-weight:bold; color:yellow;'>Enter Your Fitness Goal</span>",
    unsafe_allow_html=True
 )
 with st.form(key="user_form"):
  selected_goal=st.selectbox(label="Fitness Goal",options=["Build muscle","Lose fat","General fitness","Improve endurance"])
  experience_level=st.selectbox(label="Experience Level",options=["Beginner","Intermediate","Advanced"])
  no_of_days=st.slider("Number of Days",min_value=1, max_value=7)
  equipment_access=st.multiselect(label="Equipment Access",options=["No equipment","Home dumbbells","Full gym"])
  injury_info=st.text_area("Any Injuries?",max_chars=100)
  pressed=st.form_submit_button("Generate Plan")
  if pressed:
   st.session_state.plan = None
   if not equipment_access:
    st.warning("Please select your available equipment.")
   elif "No equipment" in equipment_access and len(equipment_access) >1:
    st.warning("Conflicting equipment availability selection")  
   else:
     with st.spinner("Generating your workout plan..."):
      plan=generate_workout_plan(
            goal=selected_goal,
            experience=experience_level,
            days_per_week=no_of_days,
            equipment=equipment_access,
            injuries=injury_info
        )
      st.session_state.plan = plan
  if st.session_state.plan:
   st.markdown(st.session_state.plan)
if __name__=="__main__":
 if "plan" not in st.session_state:
   st.session_state.plan = None
 build_UI()
