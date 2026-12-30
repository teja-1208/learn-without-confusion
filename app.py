
import streamlit as st

st.set_page_config(
    page_title="Learn Without Confusion",
    page_icon="📚",
    layout="wide"
)

# Remember the learner's current scene
if "scene" not in st.session_state:
    st.session_state.scene = 0

st.title("📚 Learn Without Confusion")
st.subheader("Everyone deserves a chance to understand.")
st.success("Learning Without Judgment ❤️")

st.divider()

if st.session_state.scene == 0:

    st.header("🐍 Python Variables")

    st.write(
        "Everyone learns differently. Choose where you'd like to begin."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("📖 Learn from Basics")
        st.write("Understand variables through a real-life story.")

        if st.button("Start Learning", key="learn"):
            st.session_state.scene = 1
            st.rerun()

    with col2:
        st.subheader("💻 Explore Practically")
        st.write("Experiment with variables in a billing simulator.")

        if st.button("Explore", key="explore"):
            st.session_state.scene = 4
            st.rerun()

    with col3:
        st.subheader("🎯 Test My Knowledge")
        st.write("Already know variables? Check your understanding.")

        if st.button("Take Assessment", key="assessment"):
            st.session_state.scene = 5
            st.rerun()


elif st.session_state.scene == 1:

    st.header("☕ Scene 1: Welcome to Happy Coffee Corner")

    st.write("""
    Imagine you've always dreamed of opening a coffee shop.

    Today, your dream has finally come true!

    You've named your shop **Happy Coffee Corner**.

    You arrange the tables, prepare the coffee machine,
    and display your menu.

    **One cup of coffee costs ₹50.**

    Everything is ready for your first customer!
    """)

elif st.session_state.scene == 2:
    st.header("🧑 Scene 2: Your First Customer")

    st.info("Customer: Good morning! I'd like three coffees, please.")

    st.write("""
    You smile and accept the order.

    One coffee costs ₹50.

    The customer wants three coffees.

    How much should the customer pay?
    """)

elif st.session_state.scene == 3:
    st.header("🧮 Scene 3: Calculate the Bill")

    st.write("""
    Let's calculate the total.

    **Coffee price = ₹50**

    **Quantity = 3**

    **Total = 50 × 3 = ₹150**

    Wonderful! You've completed your first sale.
    """)

elif st.session_state.scene == 4:

    st.header("🐍 Scene 4: Understanding Python Variables")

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

    st.markdown("### 4. Need Help?")

    with st.expander("❤️ Explore the Calculation Again"):

        st.write(
            "Change the quantity above and observe "
            "how the Python code and total bill respond."
        )

        st.info(
            "The quantity variable changes, so the calculated total changes."
        )

    st.divider()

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
elif st.session_state.scene == 5:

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

    if st.button("🏠 Return to Home", key="assessment_home"):
        st.session_state.scene = 0
        st.rerun()
# Beautiful navigation buttons
if 1 <= st.session_state.scene <= 4:

    st.divider()

    st.markdown(
        f"### 🌸 Your Learning Journey: Scene {st.session_state.scene} of 4"
    )

    st.progress(st.session_state.scene / 4)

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
