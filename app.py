from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="Learn Without Confusion",
    page_icon="📚",
    layout="wide"
)


# BEGIN VISUAL REDESIGN
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #FAF7FF, #F0FFF9);
}

h1, h2, h3 {
    color: #42316B !important;
}

.stButton > button {
    background: #7554C8;
    color: white !important;
    border-radius: 14px;
    border: none;
    padding: 0.7rem 1.5rem;
}

.stButton > button:hover {
    background: #6243B5;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)
# END VISUAL REDESIGN

# Remember the learner's current scene
if "scene" not in st.session_state:
    st.session_state.scene = 0

st.title("📚 Learn Without Confusion")
st.subheader("Everyone deserves a chance to understand.")
st.success("Learning Without Judgment ❤️")

st.divider()

if st.session_state.scene == 0:

    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #FFFFFF, #EEE5FF);
        padding: 45px;
        border-radius: 28px;
        box-shadow: 0 10px 30px rgba(90,60,150,0.12);
        margin-bottom: 35px;
        text-align:center;
    ">
        <h1 style="color:#42316B;">Welcome to Learn Without Confusion</h1>

        <p style="
            font-size:22px;
            color:#42316B;
            margin-top:20px;
        ">
            Learning becomes easier when concepts feel familiar.
        </p>

        <p style="
            font-size:17px;
            color:#555;
        ">
            Explore Python through stories, practical experiences,
            and simple challenges.
        </p>
    </div>
    """.replace("\n", ""), unsafe_allow_html=True)

    st.markdown("## 🐍 Choose Your Learning Adventure")

    st.write("Everyone learns differently. Choose where you'd like to begin.")


    # BEGIN HOMEPAGE CARD DESIGN
    st.markdown("""
    <style>
    div[data-testid="stColumn"] {
        border-radius: 22px;
        padding: 24px;
        box-shadow: 0 8px 25px rgba(90,60,150,0.12);
        border: 1px solid #E3D9F7;
    }

    div[data-testid="stColumn"]:nth-child(1) {
        background: #F1E9FF;
    }

    div[data-testid="stColumn"]:nth-child(2) {
        background: #E7F8F1;
    }

    div[data-testid="stColumn"]:nth-child(3) {
        background: #FFF0E6;
    }

    div[data-testid="stColumn"] .stButton > button {
        width: 100%;
        border-radius: 14px;
        background: #7554C8;
        color: white;
        font-weight: 600;
    }
    </style>
    """.replace("\n", ""), unsafe_allow_html=True)
    # END HOMEPAGE CARD DESIGN

    col1, col2, col3 = st.columns(3, gap="large")


    with col1:
        st.subheader("📖 Learn Through Stories")
        st.write("Understand Python variables through a real-life coffee-shop story.")

        if st.button("Start My Story →", key="learn"):
            st.session_state.scene = 1
            st.rerun()

    with col2:
        st.subheader("💻 Explore Practically")
        st.write("Experiment with variables using our interactive billing simulator.")

        if st.button("Let's Explore →", key="explore"):
            st.session_state.scene4_slide = 0
            st.session_state.scene = 4
            st.rerun()

    with col3:
        st.subheader("🎯 Test My Knowledge")
        st.write("Challenge yourself and discover what you've learned.")

        if st.button("Take the Challenge →", key="assessment"):
            st.session_state.scene5_slide = 0
            st.session_state.scene = 5
            st.rerun()

elif st.session_state.scene == 1:

    st.markdown("### ☕ Scene 1: Welcome to Happy Coffee Corner")

    st.image(
        str(Path(__file__).resolve().parent / "coffee_shop.png"),
        use_container_width=True
    )


    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #FFFFFF, #F2EAFF);
        padding: 35px;
        border-radius: 24px;
        box-shadow: 0 8px 25px rgba(90, 60, 150, 0.12);
        margin-top: 20px;
        margin-bottom: 25px;
    ">

    <h2 style="color:#42316B;">Your Coffee Shop Adventure Begins!</h2>

    <p style="font-size:19px; line-height:1.8; color:#333;">
    Imagine you've always dreamed of opening a coffee shop.
    Today, your dream has finally come true!
    </p>

    <p style="font-size:19px; line-height:1.8; color:#333;">
    You've named it <b>Happy Coffee Corner</b>.
    You arrange the tables, prepare the coffee machine,
    and display your menu.
    </p>

    <div style="
        background:#E5D8FF;
        padding:18px;
        border-radius:14px;
        text-align:center;
        font-size:23px;
        font-weight:bold;
        color:#42316B;
    ">
    ☕ One Cup of Coffee = ₹50
    </div>

    <p style="font-size:19px; margin-top:22px; color:#333;">
    Everything is ready for your first customer!
    </p>

    </div>
    """, unsafe_allow_html=True)

elif st.session_state.scene == 2:

    st.markdown("## ☕ Scene 2: Your First Customer")

    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #FFFFFF, #E9F8F1);
        padding: 40px;
        border-radius: 25px;
        box-shadow: 0 8px 25px rgba(60,120,90,0.12);
        margin: 20px 0;
    ">

        <h2 style="color:#42316B;">A Customer Walks In!</h2>

        <p style="font-size:19px; color:#333;">
            Your first customer arrives at Happy Coffee Corner.
        </p>

        <div style="
            background:#D7F4E6;
            padding:22px;
            border-radius:15px;
            font-size:20px;
            color:#245C45;
            margin:20px 0;
        ">
            🗣️ Customer: "Good morning! I'd like three coffees, please."
        </div>

        <p style="font-size:19px; color:#333;">
            You smile and accept the order.
        </p>

        <div style="
            background:#F0E8FF;
            padding:20px;
            border-radius:15px;
            text-align:center;
            font-size:21px;
            font-weight:bold;
            color:#42316B;
        ">
            ☕ Coffee Price: ₹50 &nbsp; | &nbsp; Quantity: 3
        </div>

        <p style="
            font-size:21px;
            font-weight:600;
            color:#42316B;
            margin-top:25px;
            text-align:center;
        ">
            💭 How much should the customer pay?
        </p>

    </div>
    """.replace("\n", ""), unsafe_allow_html=True)


elif st.session_state.scene == 3:

    st.markdown("## 🧾 Scene 3: Calculate the Bill")

    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #FFFFFF, #FFF1E6);
        padding:40px;
        border-radius:25px;
        box-shadow:0 8px 25px rgba(150,90,40,0.12);
        margin:20px 0;
    ">

        <h2 style="color:#42316B;">Let's Calculate Together!</h2>

        <p style="font-size:19px; color:#333;">
            Your customer ordered three coffees.
            Let's find the total bill.
        </p>

        <div style="
            background:#FFE2C9;
            padding:25px;
            border-radius:18px;
            text-align:center;
            color:#7A421E;
            font-size:22px;
            font-weight:bold;
            margin:20px 0;
        ">
            ☕ ₹50 × 3 = ₹150
        </div>

        <p style="
            font-size:20px;
            color:#42316B;
            text-align:center;
        ">
            🎉 Wonderful! You've completed your first sale.
        </p>

    </div>
    """.replace("\n", ""), unsafe_allow_html=True)

elif st.session_state.scene == 4:


    # BEGIN SCENE 4 DESIGN
    st.markdown("""
    <style>
    div[data-testid="stExpander"] {
        background: #F1E9FF;
        border-radius: 18px;
        border: 1px solid #DCCBFF;
    }

    div[data-testid="stCodeBlock"] {
        border-radius: 16px;
        overflow: hidden;
    }

    div[data-testid="stForm"] {
        background: #E7F8F1;
        padding: 22px;
        border-radius: 20px;
        border: 1px solid #C8EBDD;
    }
    </style>
    """.replace("\n", ""), unsafe_allow_html=True)
    # END SCENE 4 DESIGN

    st.header("🐍 Scene 4: Understanding Python Variables")


    if "scene4_slide" not in st.session_state:
        st.session_state.scene4_slide = 0

    slide_titles = [
        "📖 Understand Variables",
        "☕ Billing Simulator",
        "🧠 Try It Yourself",
        "❤️ Need Help?",
        "📚 Final Challenge"
    ]

    current_slide = st.session_state.scene4_slide

    st.markdown(
        f"### ✨ {slide_titles[current_slide]}"
    )

    st.caption(f"Slide {current_slide + 1} of 5")

    if current_slide == 0:
        st.markdown("### 1. Understand the Concept")

        st.write("""
        Imagine you're managing Happy Coffee Corner.

        Customers order different quantities of coffee.

        Instead of rewriting every calculation, we can
        give important values meaningful names.

        In Python, these names are called **variables**.

        A variable is a name that refers to a value.
        """)

        st.code("""
    coffee_price = 50
    quantity = 3

    total = coffee_price * quantity

    print(total)
    """, language="python")

        with st.expander("🧠 Explain This Code"):

            st.write("""
            **coffee_price = 50**

            We assign the coffee price to a variable.

            **quantity = 3**

            We assign the number of coffees ordered.

            **total = coffee_price * quantity**

            Python multiplies the price by the quantity.

            **print(total)**

            Python displays the result.
            """)

        st.divider()


    if current_slide == 1:
        st.markdown("### 2. Explore the Billing Simulator")

        st.write(
            "Change the quantity and observe how the bill and code change."
        )

        coffee_price = 50

        quantity = st.number_input(
            "Order Quantity",
            min_value=1,
            max_value=20,
            value=3,
            step=1,
            key="billing_quantity"
        )

        total = coffee_price * quantity

        col1, col2, col3 = st.columns(3)

        col1.metric("Unit Price", "₹50")
        col2.metric("Quantity", quantity)
        col3.metric("Total Bill", f"₹{total}")

        st.code(
            f"""coffee_price = {coffee_price}
    quantity = {quantity}

    total = coffee_price * quantity

    print(total)""",
            language="python"
        )

        st.divider()


    if current_slide == 2:
        st.markdown("### 3. Try It Yourself")

        st.write("""
        A customer orders coffee.

        Each coffee costs ₹50.

        Calculate the total bill.
        """)

        practice_quantity = st.number_input(
            "Number of coffees",
            min_value=1,
            max_value=20,
            value=5,
            key="practice_quantity"
        )

        practice_answer = st.number_input(
            "Your calculated total (₹)",
            min_value=0,
            step=10,
            key="practice_answer"
        )

        if st.button("Check My Answer", key="practice_check"):

            correct = 50 * practice_quantity

            if practice_answer == correct:
                st.success("Correct! You've calculated the bill.")
            else:
                st.info(
                    "That's okay. Try multiplying ₹50 by the quantity."
                )

        st.divider()


    if current_slide == 3:
        st.markdown("### 4. Need Help?")

        with st.expander("❤️ Explore the Calculation Again"):

            st.write(
                "Return to Slide 2: Billing Simulator. "
                "Change the quantity to see how the total bill and Python code respond."
            )

            st.info(
                "The quantity variable changes, so the calculated total changes."
            )

        st.divider()


    if current_slide == 4:
        st.markdown("### 5. Final Understanding Challenge")

        st.write("""
        **New Situation: City Bookstore**

        You are helping a bookstore calculate customer bills.

        One notebook costs ₹40.

        A customer purchases six notebooks.

        Complete the Python calculation using the correct variables.
        """)

        st.code("""
    notebook_price = 40
    quantity = 6

    total = ________ * ________

    print(total)
    """, language="python")

        col1, col2 = st.columns(2)

        with col1:
            first_variable = st.selectbox(
                "Choose the first variable",
                ["Select", "notebook_price", "quantity", "total"],
                key="first_variable"
            )

        with col2:
            second_variable = st.selectbox(
                "Choose the second variable",
                ["Select", "notebook_price", "quantity", "total"],
                key="second_variable"
            )

        if st.button("Check My Code", key="check_code"):

            correct_variables = {"notebook_price", "quantity"}

            if (
                first_variable != second_variable
                and {first_variable, second_variable} == correct_variables
            ):

                st.success(
                    "Excellent! You've used the correct variables."
                )

                st.code("""
    total = notebook_price * quantity

    print(total)
    """, language="python")

                st.info("Output: ₹240")

            else:

                st.info(
                    "Not quite yet. Think about which variable stores "
                    "the price and which stores the quantity."
                )

        st.caption(
            "Learning is about understanding, not getting everything right immediately."
        )


    st.divider()

    previous_col, next_col = st.columns(2)

    with previous_col:
        if st.button(
            "⬅ Previous Slide",
            disabled=current_slide == 0,
            key="scene4_previous_slide"
        ):
            st.session_state.scene4_slide -= 1
            st.rerun()

    with next_col:
        if st.button(
            "Next Slide ➡",
            disabled=current_slide == 4,
            key="scene4_next_slide"
        ):
            st.session_state.scene4_slide += 1
            st.rerun()
elif st.session_state.scene == 5:


    # BEGIN SCENE 5 DESIGN
    st.markdown("""
    <style>
    div[data-testid="stRadio"] {
        background: #FFF0E6;
        padding: 20px;
        border-radius: 18px;
        border: 1px solid #FFD9BF;
    }

    div[data-testid="stTextInput"] {
        background: #F5EEFF;
        padding: 15px;
        border-radius: 15px;
    }

    div[data-testid="stAlert"] {
        border-radius: 16px;
    }
    </style>
    """.replace("\n", ""), unsafe_allow_html=True)
    # END SCENE 5 DESIGN

    st.header("🎯 Test My Knowledge")

    st.subheader("Python Variables: Skill Check")

    st.write("""
    Already familiar with Python variables?

    Great! Let's discover what you understand.

    This is not an exam.

    There is no timer and no pressure.

    You'll explore three skills:

    1. Understanding variables
    2. Reading Python code
    3. Applying variables to practical problems

    You can always return to the learning activities
    if you need more practice.
    """)

    st.info(
        "❤️ Learning Without Judgment: "
        "Your mistakes help us identify what you can practice."
    )

    st.divider()


    if "scene5_slide" not in st.session_state:
        st.session_state.scene5_slide = 0

    assessment_titles = [
        "🧠 Understanding Variables",
        "💻 Predict Python Output",
        "🎯 Real-World Challenge"
    ]

    current_assessment = st.session_state.scene5_slide

    st.markdown(
        f"### ✨ {assessment_titles[current_assessment]}"
    )

    st.caption(f"Assessment {current_assessment + 1} of 3")

    if current_assessment == 0:
        st.subheader("🧠 Activity 1: Understanding Variables")

        st.code("student_age = 21", language="python")

        st.write("What is the variable name in this code?")

        answer1 = st.radio(
            "Choose your answer:",
            ["student_age", "21", "="],
            index=None,
            key="question1"
        )

        if st.button("Check Answer", key="check_question1"):

            if answer1 == "student_age":
                st.success("Correct! student_age is the variable name.")

            elif answer1 is None:
                st.info("Please select an answer first.")

            else:
                st.info(
                    "Not quite! A variable is a name "
                    "that refers to a value. Try again."
                )

        st.divider()


    if current_assessment == 1:
        st.subheader("💻 Activity 2: Predict the Python Output")

        st.write("""
        Imagine you're calculating the bill for a customer.

        Look at the following Python program.
        """)

        st.code("""
    price = 100
    quantity = 3

    total = price * quantity

    print(total)
    """, language="python")

        st.write("What will Python display?")

        answer2 = st.radio(
            "Choose the correct output:",
            ["100", "300", "3", "Error"],
            index=None,
            key="question2"
        )

        if st.button("Check Activity 2", key="check_question2"):

            if answer2 is None:
                st.info("Please choose an answer first.")

            elif answer2 == "300":
                st.success(
                    "Correct! Python multiplies 100 by 3, giving 300."
                )

            else:
                st.info(
                    "Not quite! Look at the multiplication operator (*) "
                    "and try calculating price × quantity."
                )

        st.divider()


    if current_assessment == 2:
        st.subheader("🎯 Activity 3: Solve a Real-World Problem")

        st.write("""
        **City Bookstore: Customer Billing**

        You are helping a bookstore calculate customer bills.

        A customer purchases:

        - 4 notebooks costing ₹40 each
        - 2 pens costing ₹15 each

        Complete the Python calculation below.
        """)

        st.code("""
    notebook_price = 40
    pen_price = 15

    notebook_quantity = 4
    pen_quantity = 2

    total = __________

    print(total)
    """, language="python")

        learner_code = st.text_input(
            "Write the calculation for total:",
            key="activity3_code"
        )

        if st.button("Check My Solution", key="check_activity3"):

            if not learner_code.strip():

                st.info(
                    "Try writing a calculation using the variables provided."
                )

            else:

                # Accept valid expressions without executing user code
                valid_expressions = {
                    "(notebook_price*notebook_quantity)+(pen_price*pen_quantity)",
                    "notebook_price*notebook_quantity+pen_price*pen_quantity",
                    "(pen_price*pen_quantity)+(notebook_price*notebook_quantity)",
                    "pen_price*pen_quantity+notebook_price*notebook_quantity",
                    "notebook_quantity*notebook_price+pen_quantity*pen_price",
                    "pen_quantity*pen_price+notebook_quantity*notebook_price"
                }

                cleaned = learner_code.replace(" ", "")

                if cleaned in valid_expressions:

                    st.success(
                        "Excellent! You've used Python variables correctly."
                    )

                    st.info("The total customer bill is ₹190.")

                else:

                    st.info(
                        "Not quite yet. Check how you calculate "
                        "the notebook cost and pen cost, then combine them."
                    )



    st.divider()

    previous_col, next_col = st.columns(2)

    with previous_col:
        if st.button(
            "⬅ Previous Question",
            disabled=current_assessment == 0,
            key="assessment_previous"
        ):
            st.session_state.scene5_slide -= 1
            st.rerun()

    with next_col:
        if st.button(
            "Next Question ➡",
            disabled=current_assessment == 2,
            key="assessment_next"
        ):
            st.session_state.scene5_slide += 1
            st.rerun()

    if st.button("🏠 Return to Home", key="assessment_home"):
        st.session_state.scene = 0
        st.rerun()
# Beautiful navigation buttons
if 1 <= st.session_state.scene <= 4:

    st.divider()

    st.markdown(
        f"### 🌸 Your Story Unfolds: Scene {st.session_state.scene} of 4"
    )


    # Story milestones
    milestones = [
        ("🌱", "A New Beginning"),
        ("☕", "Your First Customer"),
        ("🧾", "Let's Calculate"),
        ("🐍", "Discover Variables")
    ]

    milestone_html = """
    <div class="story-milestones">
    """

    for number, (icon, title) in enumerate(milestones, start=1):

        if number < st.session_state.scene:
            status = "completed"
        elif number == st.session_state.scene:
            status = "current"
        else:
            status = "upcoming"

        milestone_html += f"""
        <div class="milestone {status}">
            <div class="milestone-circle">{icon}</div>
            <div class="milestone-title">{title}</div>
        </div>
        """

    milestone_html += "</div>"

    st.markdown("""
    <style>
    .story-milestones {
        display: flex;
        justify-content: space-between;
        gap: 12px;
        margin: 25px 0;
    }

    .milestone {
        flex: 1;
        text-align: center;
        position: relative;
    }

    .milestone-circle {
        width: 55px;
        height: 55px;
        border-radius: 50%;
        margin: auto;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 25px;
        background: #E9DFFF;
        border: 3px solid #D5C4FF;
    }

    .milestone-title {
        margin-top: 10px;
        font-size: 14px;
        font-weight: 600;
        color: #42316B;
    }

    .milestone.completed .milestone-circle {
        background: #B8E8D0;
        border-color: #77C9A0;
    }

    .milestone.current .milestone-circle {
        background: #7554C8;
        border-color: #50309B;
        box-shadow: 0 0 15px rgba(117,84,200,0.35);
    }

    .milestone.upcoming {
        opacity: 0.55;
    }

    @media (max-width: 600px) {
        .story-milestones {
            gap: 5px;
        }

        .milestone-circle {
            width: 38px;
            height: 38px;
            font-size: 18px;
        }

        .milestone-title {
            font-size: 11px;
        }
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown(milestone_html.replace('\n', ''), unsafe_allow_html=True)


    st.write("")

    col1, col2 = st.columns(2, gap="large")

    with col1:
        if st.button(
            "⬅ Back to Previous Scene",
            use_container_width=True
        ):
            st.session_state.scene -= 1
            st.rerun()

    with col2:
        if st.session_state.scene < 4:

            if st.button(
                "Continue My Journey ➜",
                type="primary",
                use_container_width=True
            ):
                st.session_state.scene += 1
                st.rerun()

        else:
            if st.button(
                "🏠 Back to Home",
                type="primary",
                use_container_width=True
            ):
                st.session_state.scene = 0
                st.rerun()


# Learner feedback section
st.divider()

st.subheader("📝 Help Us Improve Learn Without Confusion")

st.write(
    "Thank you for exploring our Python Variables lesson! "
    "Your honest feedback will help us improve the learning experience."
)

st.link_button(
    "❤️ Share Your Feedback",
    "https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=DQSIkWdsW0yxEjajBLZtrQAAAAAAAAAAAAN__462u7xUNjQ1NzU3SExDQVpNTklKTVRZMDY3QVBZOS4u",
    use_container_width=True
)
