
import streamlit as st

from ai import (
    search_multiple_analyses,
    search_natural_language,
    generate_answer,
    compare_analyses,
    tube_types,
    analysis_tubes,
    laboratory_procedures
)

# ==========================================
# 1. Page configuration
# ==========================================

st.set_page_config(
    page_title="AI Laboratory Assistant",
    page_icon="🧪",
    layout="centered"
)

# ==========================================
# 2. Custom design
# ==========================================

st.markdown("""
<style>

    .main {
        background-color: #f7f9fc;
    }

    .block-container {
        max-width: 1000px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .main-title {
        color: #17365d;
        font-size: 54px;
        font-weight: bold;
        text-align: center;
        width: 100%;
        line-height: 1.3;
        white-space: normal;
        overflow-wrap: break-word;
        margin-bottom: 10px;
    }

    .subtitle {
        color: #64748b;
        font-size: 18px;
        text-align: center;
        width: 100%;
        line-height: 1.5;
        white-space: normal;
        margin-bottom: 25px;
    }

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. Header
# ==========================================

st.markdown(
    '<div class="main-title">'
    '<span style="font-size:40px;">🧪</span> '
    'AI Laboratory Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Laboratory analysis search and tube information'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# ==========================================
# 4. Analysis search
# ==========================================

st.subheader("🔍 Analysis Search")

with st.form("analysis_search_form"):

    analysis_name = st.text_input(
        "Enter one or more analyses:",
        placeholder="Example: Hb, INR, CRP"
    )

    submitted = st.form_submit_button(
        "🔍 Search",
        type="primary",
        use_container_width=True
    )

# ==========================================
# 5. Process search
# ==========================================

if submitted:

    if analysis_name.strip():

        # Assistant Answer

        st.subheader("🤖 Assistant Answer")

        if "compare" in analysis_name.lower() or "difference" in analysis_name.lower():

            answer = compare_analyses(analysis_name)

            if answer:
                st.info(answer)
            else:
                st.warning("Please mention two analyses to compare.")

        else:
            answer = generate_answer(analysis_name)
            st.info(answer)

        # Check if the user entered a natural language question

        if "?" in analysis_name or any(
            word in analysis_name.lower().split()
            for word in ["which", "what", "find", "tell", "show", "compare", "difference"]
        ):

            found_analyses = search_natural_language(
                analysis_name
            )

            not_found = []

            if not found_analyses:
                not_found = [analysis_name]

        else:

            found_analyses, not_found = search_multiple_analyses(
                analysis_name
            )

# ==========================================
# 6. Analysis Results
# ==========================================

        if found_analyses:

            st.subheader("📋 Analysis Results")

            for analysis, category in found_analyses:

                tube_info = analysis_tubes.get(analysis)

                with st.container(border=True):

                    st.markdown("### 🧪 " + analysis)

                    st.write(
                        "**Category:**",
                        category.replace("_", " ").title()
                    )

                    if tube_info:

                        tube = tube_types[tube_info["tube"]]
                        color = tube["color"]

                        emoji = {
                            "Green": "🟢",
                            "Yellow": "🟡",
                            "Blue": "🔵",
                            "Purple": "🟣",
                            "Pink": "🌸",
                            "Dark blue": "⚫",
                            "Grey": "⚪",
                            "Light green": "🟩"
                        }.get(color, "🧪")

                        st.write(
                            "**Tube color:**",
                            emoji,
                            color
                        )

                        st.write(
                            "**Additive:**",
                            tube["additive"]
                        )

                    else:

                        st.warning(
                            "Tube information not verified."
                        )

            # ==========================================
            # 7. Tube Summary
            # ==========================================

            if len(found_analyses) > 1:

                st.subheader("📋 Tube Summary")

                tubes_used = {}

                for analysis, category in found_analyses:

                    tube_key = analysis_tubes.get(
                        analysis, {}
                    ).get("tube")

                    if tube_key:

                        if tube_key not in tubes_used:
                            tubes_used[tube_key] = []

                        tubes_used[tube_key].append(analysis)

                for tube_key, analyses in tubes_used.items():

                    tube = tube_types[tube_key]

                    with st.container(border=True):

                        st.write(
                            "**Tube color:**",
                            tube["color"]
                        )

                        st.write(
                            "**Additive:**",
                            tube["additive"]
                        )

                        st.write("**Analyses:**")

                        for item in analyses:
                            st.write("- " + item)

                st.info(
                    "Different tube types: "
                    + str(len(tubes_used))
                )

                st.caption(
                    "Preliminary tube-type summary, "
                    "not a confirmed number of physical tubes."
                )

        # ==========================================
        # 8. Unknown analyses
        # ==========================================

        if not_found:

            st.warning(
                "No matching analysis found for: "
                + ", ".join(not_found)
            )

    else:

        st.warning("Please enter an analysis name.")

# ==========================================
# 9. All analyses
# ==========================================

st.divider()

with st.expander("📚 Show all analyses"):

    for category, analyses in laboratory_procedures.items():

        st.markdown(
            "**" + category.replace("_", " ").title() + "**"
        )

        for analysis in analyses:

            st.write("- " + analysis)
