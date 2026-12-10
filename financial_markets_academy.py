import streamlit as st
import pandas as pd
import numpy as np
from importlib import import_module

try:
    go = import_module("plotly.graph_objects")
except ModuleNotFoundError:
    go = None

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Financial Markets Academy",
    page_icon="📈",
    layout="wide"
)

# ==========================================
# COURSE CONTENT
# ==========================================

COURSES = {
    "Financial Fundamentals": {
        "Basic": [
            {
                "title": "Introduction to Finance",
                "content": """
                ### What is Finance?

                Finance is the management of money, investments,
                savings and financial resources.

                **Important concepts**
                - Income and expenses
                - Savings and investments
                - Assets and liabilities
                - Inflation
                - Compound interest
                """
            },
            {
                "title": "Understanding Mutual Funds",
                "content": """
                ### Mutual Funds

                A mutual fund pools money from multiple investors
                and invests according to its investment objective.

                **Types**
                - Equity funds
                - Debt funds
                - Hybrid funds
                - Index funds
                - Exchange Traded Funds (ETFs)
                """
            },
            {
                "title": "Power of Compounding",
                "content": """
                ### Compound Interest

                Compounding means earning returns on the
                accumulated amount, including previous returns.

                Formula:

                A = P (1 + r/n)^(nt)

                Where:
                - P = Principal
                - r = Annual interest rate
                - n = Compounding frequency
                - t = Number of years
                """
            }
        ],
        "Intermediate": [
            {
                "title": "Asset Allocation",
                "content": """
                ### Asset Allocation

                Understand how financial assets are classified.

                - Equity
                - Debt
                - Gold
                - Real estate
                - Cash equivalents

                Learn diversification, correlation and risk.
                """
            },
            {
                "title": "Investment Risk",
                "content": """
                ### Understanding Risk

                - Market risk
                - Inflation risk
                - Liquidity risk
                - Credit risk
                - Interest rate risk

                Risk and return are important concepts in
                evaluating investments.
                """
            }
        ],
        "Advanced": [
            {
                "title": "Portfolio Theory",
                "content": """
                ### Modern Portfolio Theory

                Learn:
                - Diversification
                - Correlation
                - Portfolio volatility
                - Efficient frontier
                - Risk-adjusted returns
                """
            }
        ]
    },

    "Technical Analysis": {
        "Basic": [
            {
                "title": "Introduction to Technical Analysis",
                "content": """
                ### What is Technical Analysis?

                Technical analysis studies historical market
                prices and trading volume.

                Three commonly discussed principles:

                1. Price reflects available market information.
                2. Prices can move in trends.
                3. Historical patterns can be studied.

                **Topics**
                - Candlestick charts
                - Line charts
                - Bar charts
                - Price action
                - Market trends
                """
            },
            {
                "title": "Candlestick Patterns",
                "content": """
                ### Understanding Candlesticks

                A candlestick represents four values:

                - Open
                - High
                - Low
                - Close

                Common patterns:
                - Doji
                - Hammer
                - Shooting Star
                - Engulfing
                - Morning Star
                - Evening Star
                """
            },
            {
                "title": "Support and Resistance",
                "content": """
                ### Support and Resistance

                Support is an area where buying interest
                has historically appeared.

                Resistance is an area where selling interest
                has historically appeared.

                Learn:
                - Horizontal levels
                - Trendlines
                - Breakouts
                - False breakouts
                """
            },
            {
                "title": "Volume Analysis",
                "content": """
                ### Trading Volume

                Volume represents the quantity of shares
                or contracts traded during a period.

                Study:
                - Volume spikes
                - Volume confirmation
                - Price-volume relationship
                - Volume trends
                """
            }
        ],
        "Intermediate": [
            {
                "title": "Moving Averages",
                "content": """
                ### Moving Averages

                Moving averages smooth price data.

                Common types:
                - Simple Moving Average (SMA)
                - Exponential Moving Average (EMA)

                Common periods:
                - 20 EMA
                - 50 EMA
                - 100 EMA
                - 200 EMA

                Learn crossovers and trend identification.
                """
            },
            {
                "title": "Relative Strength Index",
                "content": """
                ### RSI

                RSI is a momentum indicator ranging from 0 to 100.

                Traditional reference levels:
                - Above 70: Often considered overbought
                - Below 30: Often considered oversold

                Learn:
                - RSI divergence
                - RSI failure swings
                - Momentum analysis
                """
            },
            {
                "title": "MACD Indicator",
                "content": """
                ### Moving Average Convergence Divergence

                MACD is a trend-following momentum indicator.

                Components:
                - MACD line
                - Signal line
                - Histogram

                Learn crossovers, momentum and divergence.
                """
            },
            {
                "title": "Fibonacci Analysis",
                "content": """
                ### Fibonacci Retracement

                Common Fibonacci levels:

                - 23.6%
                - 38.2%
                - 50%
                - 61.8%
                - 78.6%

                Study retracements and extensions.
                """
            }
        ],
        "Advanced": [
            {
                "title": "Market Structure",
                "content": """
                ### Market Structure

                Learn:
                - Higher highs
                - Higher lows
                - Lower highs
                - Lower lows
                - Break of Structure
                - Change of Character
                - Trend transitions
                """
            },
            {
                "title": "Multi-Timeframe Analysis",
                "content": """
                ### Multi-Timeframe Analysis

                Study market behaviour across:

                - Monthly
                - Weekly
                - Daily
                - 1-hour
                - 15-minute
                - 5-minute

                Understand how different timeframes
                provide different perspectives.
                """
            },
            {
                "title": "Strategy Development",
                "content": """
                ### Strategy Development

                Learn to document:

                - Entry conditions
                - Exit conditions
                - Risk parameters
                - Market conditions
                - Historical testing
                - Performance evaluation

                Historical performance does not guarantee
                future results.
                """
            }
        ]
    },

    "Fundamental Analysis": {
        "Basic": [
            {
                "title": "Introduction to Fundamental Analysis",
                "content": """
                ### What is Fundamental Analysis?

                Fundamental analysis evaluates a company's
                financial position and business performance.

                Learn:
                - Revenue
                - Profit
                - Expenses
                - Assets
                - Liabilities
                - Cash flow
                """
            },
            {
                "title": "Financial Statements",
                "content": """
                ### Three Important Financial Statements

                1. Profit and Loss Statement
                2. Balance Sheet
                3. Cash Flow Statement

                Understand how these statements connect.
                """
            }
        ],
        "Intermediate": [
            {
                "title": "Financial Ratios",
                "content": """
                ### Important Financial Ratios

                - P/E Ratio
                - P/B Ratio
                - ROE
                - ROCE
                - Debt-to-Equity
                - Current Ratio
                - EPS

                Understand what each ratio measures and
                its limitations.
                """
            },
            {
                "title": "Business Analysis",
                "content": """
                ### Analysing a Business

                Study:
                - Business model
                - Competitive advantage
                - Industry outlook
                - Management quality
                - Revenue growth
                - Profit margins
                """
            }
        ],
        "Advanced": [
            {
                "title": "Company Valuation",
                "content": """
                ### Valuation Methods

                Learn:
                - Discounted Cash Flow
                - Relative valuation
                - Enterprise Value
                - Free Cash Flow
                - Margin of Safety

                Valuation involves assumptions and uncertainty.
                """
            }
        ]
    },

    "Futures & Options": {
        "Basic": [
            {
                "title": "Introduction to Derivatives",
                "content": """
                ### What are Derivatives?

                Derivatives are financial contracts whose
                value depends on an underlying asset.

                Main categories:
                - Futures
                - Options
                - Forwards
                - Swaps

                Understand contractual obligations and risks.
                """
            },
            {
                "title": "Understanding Calls and Puts",
                "content": """
                ### Options Basics

                A Call option gives its buyer the right,
                but not the obligation, to buy the underlying.

                A Put option gives its buyer the right,
                but not the obligation, to sell the underlying.

                Important terminology:
                - Strike price
                - Premium
                - Expiry
                - Intrinsic value
                - Time value
                """
            }
        ],
        "Intermediate": [
            {
                "title": "Options Payoff",
                "content": """
                ### Options Payoff

                Study the payoff characteristics of:

                - Long Call
                - Long Put
                - Short Call
                - Short Put

                Understand breakeven, maximum gain and
                maximum loss in simplified examples.
                """
            },
            {
                "title": "Options Greeks",
                "content": """
                ### Options Greeks

                - Delta: Price sensitivity
                - Gamma: Change in Delta
                - Theta: Time decay
                - Vega: Volatility sensitivity
                - Rho: Interest rate sensitivity

                Greeks help explain how option values change.
                """
            }
        ],
        "Advanced": [
            {
                "title": "Options Strategies and Risk",
                "content": """
                ### Strategy Analysis

                Study the payoff characteristics and risks of:

                - Spreads
                - Straddles
                - Strangles
                - Protective positions
                - Covered positions

                Focus on payoff diagrams, contractual risks,
                margin and expiry behaviour.
                """
            },
            {
                "title": "Futures Contracts",
                "content": """
                ### Futures

                A futures contract creates an obligation
                according to its contractual terms.

                Learn:
                - Contract specifications
                - Expiry
                - Mark-to-market
                - Margin
                - Basis
                - Settlement
                """
            }
        ]
    },

    "Algorithmic Trading": {
        "Basic": [
            {
                "title": "Introduction to Algo Trading",
                "content": """
                ### What is Algorithmic Trading?

                Algorithmic trading uses computer programs
                to process market data and apply predefined rules.

                Learn:
                - Rules-based systems
                - Market data
                - Signals
                - Execution concepts
                - Risk controls
                """
            },
            {
                "title": "Python for Finance",
                "content": """
                ### Python Fundamentals

                Learn:
                - Variables
                - Lists
                - Functions
                - Pandas
                - NumPy
                - Data visualization
                """
            }
        ],
        "Intermediate": [
            {
                "title": "Building Trading Indicators",
                "content": """
                ### Indicators with Python

                Learn how to calculate:

                - Simple Moving Average
                - Exponential Moving Average
                - RSI
                - MACD
                - Average True Range

                Use historical or synthetic datasets.
                """
            },
            {
                "title": "Backtesting Concepts",
                "content": """
                ### Backtesting

                Evaluate historical rules using:

                - Historical data
                - Entry and exit rules
                - Transaction costs
                - Slippage assumptions
                - Drawdown
                - Win rate
                - Profit factor

                Backtesting cannot guarantee future performance.
                """
            }
        ],
        "Advanced": [
            {
                "title": "Algorithm Architecture",
                "content": """
                ### Algo Trading Architecture

                Typical components:

                1. Data collection
                2. Data processing
                3. Signal generation
                4. Risk management
                5. Simulated order management
                6. Monitoring and reporting

                This course uses simulated execution only.
                """
            }
        ]
    }
}

# ==========================================
# QUIZ DATABASE
# ==========================================

QUIZZES = {
    "Financial Fundamentals": [
        {
            "question": "What does compounding mean?",
            "options": [
                "Losing money",
                "Earning returns on accumulated returns",
                "Paying taxes",
                "Borrowing money"
            ],
            "answer": "Earning returns on accumulated returns"
        }
    ],
    "Technical Analysis": [
        {
            "question": "What does RSI measure?",
            "options": [
                "Company revenue",
                "Market momentum",
                "Company debt",
                "Dividend yield"
            ],
            "answer": "Market momentum"
        }
    ],
    "Fundamental Analysis": [
        {
            "question": "Which statement shows company assets and liabilities?",
            "options": [
                "Balance Sheet",
                "Cash Flow Statement",
                "Trading Statement",
                "Order Book"
            ],
            "answer": "Balance Sheet"
        }
    ],
    "Futures & Options": [
        {
            "question": "What does a Call option buyer receive?",
            "options": [
                "Right to buy",
                "Right to sell",
                "Obligation to buy",
                "Guaranteed profit"
            ],
            "answer": "Right to buy"
        }
    ],
    "Algorithmic Trading": [
        {
            "question": "What is backtesting?",
            "options": [
                "Testing historical strategy rules",
                "Predicting guaranteed returns",
                "Depositing funds",
                "Opening a bank account"
            ],
            "answer": "Testing historical strategy rules"
        }
    ]
}

# ==========================================
# SESSION STATE
# ==========================================

if "completed" not in st.session_state:
    st.session_state.completed = []

if "quiz_scores" not in st.session_state:
    st.session_state.quiz_scores = {}

if "username" not in st.session_state:
    st.session_state.username = "Student"

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🎓 Financial Academy")
st.sidebar.caption("Learn | Practice | Understand")

st.sidebar.text_input(
    "Student Name",
    key="username"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Course Learning",
        "Knowledge Assessment",
        "Financial Calculators",
        "Options Payoff Explorer",
        "About Academy"
    ]
)

# ==========================================
# HEADER
# ==========================================

st.title("📈 Financial Markets & Trading Academy")
st.caption(
    "A structured learning platform for finance, "
    "investing, market analysis and financial technology."
)

st.divider()

# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.subheader(
        f"Welcome, {st.session_state.username}!"
    )

    total_courses = len(COURSES)

    total_lessons = sum(
        len(lessons)
        for course in COURSES.values()
        for lessons in course.values()
    )

    completed_count = len(st.session_state.completed)

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Courses", total_courses)
    c2.metric("Total Lessons", total_lessons)
    c3.metric("Lessons Completed", completed_count)

    progress = (
        completed_count / total_lessons
        if total_lessons else 0
    )

    st.subheader("Learning Progress")

    st.progress(progress)

    st.write(f"{progress * 100:.1f}% completed")

    st.subheader("Available Courses")

    for course in COURSES:

        with st.expander(course):

            count = sum(
                len(levels)
                for levels in COURSES[course].values()
            )

            st.write(f"Available lessons: {count}")

            for level, lessons in COURSES[course].items():
                st.write(
                    f"**{level}:** {len(lessons)} lessons"
                )

    st.info(
        "Select Course Learning from the sidebar "
        "to start your lessons."
    )

# ==========================================
# COURSE LEARNING
# ==========================================

elif page == "Course Learning":

    st.subheader("📚 Course Learning Centre")

    selected_course = st.selectbox(
        "Select Course",
        list(COURSES.keys())
    )

    selected_level = st.selectbox(
        "Select Learning Level",
        ["Basic", "Intermediate", "Advanced"]
    )

    lessons = COURSES[selected_course][selected_level]

    lesson_names = [
        lesson["title"] for lesson in lessons
    ]

    selected_lesson = st.selectbox(
        "Select Lesson",
        lesson_names
    )

    lesson = next(
        item for item in lessons
        if item["title"] == selected_lesson
    )

    lesson_id = (
        f"{selected_course}|"
        f"{selected_level}|"
        f"{selected_lesson}"
    )

    st.divider()

    st.markdown(lesson["content"])

    if lesson_id in st.session_state.completed:

        st.success("You have completed this lesson.")

    else:

        if st.button("Mark Lesson as Completed"):

            st.session_state.completed.append(lesson_id)

            st.success("Lesson completed!")

            st.rerun()

# ==========================================
# KNOWLEDGE ASSESSMENT
# ==========================================

elif page == "Knowledge Assessment":

    st.subheader("📝 Knowledge Assessment")

    selected_course = st.selectbox(
        "Choose Assessment",
        list(QUIZZES.keys())
    )

    questions = QUIZZES[selected_course]

    with st.form("quiz_form"):

        answers = []

        for i, question in enumerate(questions):

            st.markdown(
                f"**Q{i+1}. {question['question']}**"
            )

            answer = st.radio(
                "Choose your answer",
                question["options"],
                key=f"q_{selected_course}_{i}",
                index=None
            )

            answers.append(answer)

        submitted = st.form_submit_button(
            "Submit Assessment"
        )

    if submitted:

        score = 0

        for answer, question in zip(answers, questions):

            if answer == question["answer"]:
                score += 1

        percentage = score / len(questions) * 100

        st.session_state.quiz_scores[
            selected_course
        ] = percentage

        st.metric(
            "Your Score",
            f"{percentage:.0f}%"
        )

        if percentage == 100:
            st.success("Excellent work!")

        elif percentage >= 50:
            st.info("Good attempt. Keep learning!")

        else:
            st.warning("Review the lessons and try again.")

# ==========================================
# FINANCIAL CALCULATORS
# ==========================================

elif page == "Financial Calculators":

    st.subheader("🧮 Financial Calculators")

    calculator = st.selectbox(
        "Choose Calculator",
        [
            "Compound Interest",
            "SIP Growth Illustration",
            "Percentage Change",
            "Risk-to-Reward Illustration"
        ]
    )

    if calculator == "Compound Interest":

        principal = st.number_input(
            "Initial Amount",
            min_value=0.0,
            value=10000.0
        )

        rate = st.number_input(
            "Annual Rate (%)",
            min_value=0.0,
            value=8.0
        )

        years = st.number_input(
            "Number of Years",
            min_value=1,
            max_value=100,
            value=10
        )

        if st.button("Calculate"):

            amount = principal * (
                1 + rate / 100
            ) ** years

            st.metric(
                "Illustrative Future Value",
                f"₹{amount:,.2f}"
            )

    elif calculator == "SIP Growth Illustration":

        monthly = st.number_input(
            "Monthly Contribution (₹)",
            min_value=0.0,
            value=5000.0
        )

        annual_rate = st.number_input(
            "Illustrative Annual Return (%)",
            min_value=0.0,
            value=10.0
        )

        years = st.number_input(
            "Investment Period",
            min_value=1,
            max_value=50,
            value=10
        )

        if st.button("Calculate SIP Illustration"):

            months = years * 12
            monthly_rate = annual_rate / 1200

            if monthly_rate == 0:
                future_value = monthly * months
            else:
                future_value = (
                    monthly
                    * (
                        (1 + monthly_rate) ** months - 1
                    )
                    / monthly_rate
                )

            invested = monthly * months

            col1, col2 = st.columns(2)

            col1.metric(
                "Total Contributions",
                f"₹{invested:,.2f}"
            )

            col2.metric(
                "Illustrative Future Value",
                f"₹{future_value:,.2f}"
            )

            st.caption(
                "Illustrative calculation only. Actual returns "
                "are variable and not guaranteed."
            )

    elif calculator == "Percentage Change":

        old = st.number_input(
            "Initial Value",
            value=100.0
        )

        new = st.number_input(
            "Final Value",
            value=120.0
        )

        if st.button("Calculate Change"):

            if old != 0:

                change = ((new - old) / abs(old)) * 100

                st.metric(
                    "Percentage Change",
                    f"{change:.2f}%"
                )

            else:
                st.error("Initial value cannot be zero.")

    elif calculator == "Risk-to-Reward Illustration":

        risk = st.number_input(
            "Illustrative Risk Units",
            min_value=0.01,
            value=1.0
        )

        reward = st.number_input(
            "Illustrative Reward Units",
            min_value=0.0,
            value=2.0
        )

        if st.button("Calculate Ratio"):

            st.metric(
                "Reward-to-Risk Ratio",
                f"1 : {reward / risk:.2f}"
            )

# ==========================================
# OPTIONS PAYOFF EXPLORER
# ==========================================

elif page == "Options Payoff Explorer":

    st.subheader("📊 Educational Options Payoff Explorer")

    if go is None:
        st.error("Plotly is not installed. Install it with `pip install plotly` to use this explorer.")
        st.stop()

    st.warning(
        "This is a hypothetical learning simulation, "
        "not a live trading tool or trading recommendation."
    )

    option_type = st.selectbox(
        "Option Type",
        ["Call Buyer", "Put Buyer"]
    )

    strike = st.number_input(
        "Strike Price",
        min_value=1.0,
        value=100.0
    )

    premium = st.number_input(
        "Premium per Unit",
        min_value=0.0,
        value=5.0
    )

    st.write(
        "The following example assumes one unit, "
        "ignoring transaction costs and other charges."
    )

    prices = np.linspace(
        max(0, strike * 0.5),
        strike * 1.5,
        100
    )

    if option_type == "Call Buyer":

        payoff = np.maximum(
            prices - strike, 0
        ) - premium

    else:

        payoff = np.maximum(
            strike - prices, 0
        ) - premium

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=prices,
            y=payoff,
            mode="lines",
            name="Illustrative Net Payoff"
        )
    )

    fig.add_hline(
        y=0,
        line_dash="dash",
        annotation_text="Breakeven"
    )

    fig.add_vline(
        x=strike,
        line_dash="dot",
        annotation_text="Strike"
    )

    fig.update_layout(
        title="Hypothetical Option Payoff",
        xaxis_title="Underlying Price at Expiry",
        yaxis_title="Net Payoff per Unit",
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    breakeven = (
        strike + premium
        if option_type == "Call Buyer"
        else strike - premium
    )

    st.metric(
        "Breakeven Price",
        f"{breakeven:.2f}"
    )

    st.caption(
        "Simplified expiry illustration. Real contracts may "
        "have additional charges, settlement rules and risks."
    )

# ==========================================
# ABOUT
# ==========================================

elif page == "About Academy":

    st.subheader("About Financial Markets Academy")

    st.markdown("""
    ### Our Learning Philosophy

    Our objective is to build strong financial knowledge
    through structured and practical education.

    **Learning pillars**

    1. Understand financial concepts.
    2. Learn market analysis.
    3. Study investment principles.
    4. Understand derivatives and their risks.
    5. Explore Python and financial technology.
    6. Develop analytical thinking.

    ### Important Notice

    This platform is educational. It does not provide
    personalized financial advice, execute trades,
    connect to brokers or guarantee investment returns.

    Advanced derivatives and algorithmic trading topics
    are studied through examples and simulations only.
    """)

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Financial Markets Academy | "
    "Learn • Analyse • Understand • Practise Safely"
)
