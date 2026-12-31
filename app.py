import base64
import html
import io
import os

import numpy as np
import plotly.graph_objects as go
import streamlit as st
from PIL import Image, ImageDraw, ImageOps

# ------------------------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------------------------
st.set_page_config(
    page_title="Group 2 Linear Algebra",
    page_icon="📐",
    layout="wide",
)

EMERALD = "#AA1945"
BURGUNDY = "#E27A8B"
GOLD = "#D4A514"
IVORY = "#FBF5D9"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PHOTO_DIR = os.path.join(BASE_DIR, "photos")

MEMBERS = [
    ("Abyan Dzaky Saputra", "004202500082", "Designer", "abyan.jpeg"),
    ("Fahran Putra Wibowo", "004202500035", "Researcher / Documenter", "fahran.jpeg"),
    ("Nessa Achmar Alkha Beba", "004202500126", "Designer / Documenter", "alkha.jpeg"),
    ("Tri Ana Meilani Sitanggang", "004202500131", "Project Leader", "ana.jpeg"),
]

# ------------------------------------------------------------
# CUSTOM STYLE
# ------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@400;500;600;700&display=swap');

    .stApp {
        background: #FBF5D9;
        color: #3A1C24;
    }

    h1, h2, h3 {
        font-family: 'Cormorant Garamond', Georgia, serif !important;
        color: #AA1945 !important;
    }

    .hero {
        background: #AA1945;
        border-bottom: 4px solid #F5E8AA;
        border-radius: 14px;
        min-height: 65vh;
        box-sizing: border-box;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        padding: 48px 24px;
    }

    .hero-title {
        font-family: 'Cormorant Garamond', Georgia, serif;
        font-size: clamp(3rem, 8vw, 7rem);
        color: #F5E8AA;
        line-height: 1.05;
        font-weight: 700;
    }

    .hero-subtitle {
        color: #FBF5D9;
        font-size: 1.2rem;
        max-width: 42rem;
        margin-top: 20px;
    }

    .intro-card {
        background: rgba(170, 25, 69, 0.07);
        border-left: 5px solid #AA1945;
        border-radius: 8px;
        padding: 18px 22px;
        margin: 12px 0 22px 0;
    }

    .team-card {
        background: rgba(170, 25, 69, 0.07);
        border: 1px solid rgba(170, 25, 69, 0.25);
        border-radius: 12px;
        padding: 14px;
        min-height: 130px;
        margin-bottom: 14px;
    }

    .team-name {
        color: #AA1945;
        font-weight: 700;
        font-size: 1.05rem;
        margin-bottom: 6px;
    }

    .team-detail {
        color: #55323A;
        font-size: 0.9rem;
        line-height: 1.5;
    }

    .stMainBlockContainer {
        padding-bottom: 2rem;
    }

    [data-testid="stNumberInputContainer"] {
        background: #AA1945 !important;
        border: 2px solid #75102F !important;
    }

    [data-testid="stNumberInputContainer"] div,
    [data-testid="stNumberInputContainer"] input,
    [data-testid="stNumberInputContainer"] button {
        background: transparent !important;
        color: #FFFFFF !important;
    }

    [data-testid="stNumberInputContainer"] input {
        -webkit-text-fill-color: #FFFFFF;
        caret-color: #FFFFFF;
    }

    [data-testid="stNumberInputContainer"] svg {
        fill: #FFFFFF !important;
    }

    [data-testid="stNumberInputContainer"] button:hover {
        background: #75102F !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ------------------------------------------------------------
# HOME AND ABOUT PAGES
# ------------------------------------------------------------
def home():
    st.markdown(
        """
        <div class="hero">
            <div class="hero-title">Linear Algebra in Action</div>
            <div class="hero-subtitle">
                Industrial Engineering · Discover mathematical concepts
                through interactive visualizations.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def about():
    st.title("About the Project")
    st.write(
        "**Linear Algebra in Action** is the final project of Group 1. "
        "This interactive application helps users explore vector operations "
        "and geometric transformations through calculations and visualizations."
    )

    st.subheader("Objectives")
    st.markdown(
        "- Understand vectors and matrices as geometric objects.\n"
        "- Connect mathematical formulas with their graphical representations.\n"
        "- Explore how transformation matrices change an image.\n"
        "- Apply Python and computational tools to demonstrate Linear Algebra concepts."
    )

    st.subheader("Technologies Used")
    st.write(
        "Python, Visual Studio Code, Streamlit, NumPy, Plotly, Pillow, GitHub, "
        "and Streamlit Community Cloud."
    )


# ------------------------------------------------------------
# VECTOR OPERATIONS
# ------------------------------------------------------------
def tex(vector):
    return (
        r"\begin{pmatrix}"
        + r"\\".join(f"{value + 0.0:.4g}" for value in vector)
        + r"\end{pmatrix}"
    )


def plot_vectors(arrows, dimension):
    fig = go.Figure()

    for name, vector, colour, start in arrows:
        coordinates = np.array([start, start + vector]).T

        if dimension == 2:
            fig.add_scatter(
                x=coordinates[0],
                y=coordinates[1],
                name=name,
                mode="lines+markers",
                line=dict(color=colour, width=4),
                marker=dict(
                    symbol="arrow",
                    size=[0, 16],
                    angleref="previous",
                ),
            )
        else:
            fig.add_scatter3d(
                x=coordinates[0],
                y=coordinates[1],
                z=coordinates[2],
                name=name,
                mode="lines+markers",
                line=dict(color=colour, width=7),
                marker=dict(size=[0, 6], color=colour),
            )

    fig.update_layout(
        height=500,
        margin=dict(l=0, r=0, t=30, b=0),
        legend=dict(orientation="h"),
    )

    if dimension == 2:
        fig.update_yaxes(scaleanchor="x", scaleratio=1)
    else:
        fig.update_layout(scene_aspectmode="data")

    st.plotly_chart(fig, use_container_width=True)


def vectors():
    st.subheader("Vector Operations")
    st.write(
        "Choose an operation, enter your vector components, and see the "
        "calculation together with its graphical representation."
    )

    operation = st.selectbox(
        "Choose an operation",
        [
            "Vector Addition",
            "Vector Subtraction",
            "Scalar Multiplication",
            "Dot Product",
            "Cross Product",
            "Vector Magnitude",
            "Angle Between Two Vectors",
            "Vector Projection",
        ],
        key="vector_operation",
    )

    if operation == "Cross Product":
        dimension = 3
        st.info("Cross Product is calculated in three dimensions.")
    else:
        selected_dimension = st.radio(
            "Dimension",
            ["2D", "3D"],
            horizontal=True,
            key="vector_dimension",
        )
        dimension = 3 if selected_dimension == "3D" else 2

    def read_vector(name, defaults):
        columns = st.columns(dimension)
        values = [
            columns[index].number_input(
                f"{name} {'xyz'[index]}",
                value=float(defaults[index]),
                key=f"vector_{name}_{index}",
            )
            for index in range(dimension)
        ]
        return np.array(values, dtype=float)

    vector_a = read_vector("a", (3, 2, 1))
    one_vector_only = operation in ("Scalar Multiplication", "Vector Magnitude")
    vector_b = (
        np.zeros(dimension)
        if one_vector_only
        else read_vector("b", (1, 3, 2))
    )

    scalar = (
        st.slider("Scalar (k)", -3.0, 3.0, 2.0, 0.1, key="scalar_k")
        if operation == "Scalar Multiplication"
        else 1.0
    )

    norm_a = np.linalg.norm(vector_a)
    norm_b = np.linalg.norm(vector_b)
    origin = np.zeros(dimension)

    if operation in ("Angle Between Two Vectors", "Vector Projection") and norm_b == 0:
        st.warning("Vector b must be non-zero. Please enter a non-zero vector.")
        return

    dot_product = vector_a @ vector_b
    terms = "+".join(
        f"({vector_a[index]:g})({vector_b[index]:g})"
        for index in range(dimension)
    )

    arrows = [("a", vector_a, EMERALD, origin)]
    if not one_vector_only:
        arrows.append(("b", vector_b, BURGUNDY, origin))

    result = None
    steps = []

    if operation in ("Vector Addition", "Vector Subtraction"):
        sign = "+" if operation == "Vector Addition" else "-"
        result = vector_a + vector_b if sign == "+" else vector_a - vector_b
        parts = r"\\".join(
            f"({vector_a[index]:g}){sign}({vector_b[index]:g})"
            for index in range(dimension)
        )
        steps = [
            (
                "Add matching components."
                if sign == "+"
                else "Subtract matching components.",
                rf"a{sign}b=\begin{{pmatrix}}{parts}\end{{pmatrix}}={tex(result)}",
            )
        ]
        arrows.append((f"a {sign} b", result, GOLD, origin if sign == "+" else vector_b))

    elif operation == "Scalar Multiplication":
        result = scalar * vector_a
        parts = r"\\".join(
            f"({scalar:g})({value:g})" for value in vector_a
        )
        steps = [
            (
                "Multiply every component by k.",
                rf"ka=\begin{{pmatrix}}{parts}\end{{pmatrix}}={tex(result)}",
            )
        ]
        arrows.append(("k·a", result, GOLD, origin))

    elif operation == "Dot Product":
        steps = [
            (
                "Multiply matching components and add the products.",
                rf"a\cdot b={terms}={dot_product:.4g}",
            )
        ]

    elif operation == "Cross Product":
        result = np.cross(vector_a, vector_b)
        a1, a2, a3 = vector_a
        b1, b2, b3 = vector_b
        steps = [
            (
                "Use the cross product formula.",
                r"a\times b=\begin{pmatrix}"
                r"a_2b_3-a_3b_2\\"
                r"a_3b_1-a_1b_3\\"
                r"a_1b_2-a_2b_1"
                r"\end{pmatrix}",
            ),
            (
                "Substitute the vector components.",
                rf"\begin{{pmatrix}}({a2:g})({b3:g})-({a3:g})({b2:g})\\"
                rf"({a3:g})({b1:g})-({a1:g})({b3:g})\\"
                rf"({a1:g})({b2:g})-({a2:g})({b1:g})"
                rf"\end{{pmatrix}}={tex(result)}",
            ),
            (
                "Magnitude of the cross product.",
                rf"\|a\times b\|={np.linalg.norm(result):.4g}",
            ),
        ]
        arrows.append(("a × b", result, GOLD, origin))

    elif operation == "Vector Magnitude":
        squares = "+".join(f"({value:g})^2" for value in vector_a)
        steps = [
            (
                "Square each component, add them, and take the square root.",
                rf"\|a\|=\sqrt{{{squares}}}={norm_a:.4g}",
            )
        ]
        if norm_a > 0:
            steps.append(
                ("Unit vector: divide each component by the magnitude.", rf"\hat{{a}}={tex(vector_a / norm_a)}")
            )
        else:
            steps.append(("Unit vector is undefined for the zero vector.", r"a=\vec{0}"))

    elif operation == "Angle Between Two Vectors":
        cosine = np.clip(dot_product / (norm_a * norm_b), -1, 1)
        angle = np.degrees(np.arccos(cosine))
        steps = [
            ("Calculate the dot product.", rf"a\cdot b={terms}={dot_product:.4g}"),
            ("Calculate the vector magnitudes.", rf"\|a\|={norm_a:.4g},\quad\|b\|={norm_b:.4g}"),
            ("Substitute into the cosine formula.", rf"\cos\theta=\dfrac{{a\cdot b}}{{\|a\|\|b\|}}={cosine:.4f}"),
            ("Find the angle using inverse cosine.", rf"\theta={angle:.2f}^\circ"),
        ]

    elif operation == "Vector Projection":
        result = (dot_product / (vector_b @ vector_b)) * vector_b
        steps = [
            ("Calculate the dot products.", rf"a\cdot b={dot_product:.4g},\quad b\cdot b={vector_b @ vector_b:.4g}"),
            ("Apply the projection formula.", rf"\mathrm{{proj}}_b a=\dfrac{{a\cdot b}}{{b\cdot b}}b={tex(result)}"),
        ]
        arrows.append(("Projection of a on b", result, GOLD, origin))

    left, right = st.columns([2, 3])

    with left:
        st.subheader("Step-by-step Calculation")
        for index, (description, formula) in enumerate(steps, start=1):
            st.markdown(f"**Step {index}.** {description}")
            st.latex(formula)

        if result is not None:
            st.success(f"Result: {np.array2string(result, precision=4)}")

    with right:
        st.subheader("Vector Visualization")
        plot_vectors(arrows, dimension)


# ------------------------------------------------------------
# GEOMETRIC TRANSFORMATIONS
# ------------------------------------------------------------
def matrix_latex(matrix):
    return (
        r"\begin{bmatrix}"
        + r"\\".join(
            "&".join(f"{value + 0.0:.3g}" for value in row)
            for row in matrix
        )
        + r"\end{bmatrix}"
    )


def transformations():
    st.subheader("Geometric Transformations")
    st.write(
        "Upload an image and apply matrix transformations. You can combine "
        "multiple transformations and observe the result."
    )

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["png", "jpg", "jpeg"],
        key="transformation_image",
    )

    if uploaded_file:
        image = ImageOps.exif_transpose(Image.open(uploaded_file)).convert("RGBA")
        image.thumbnail((320, 320))
    else:
        image = Image.new("RGBA", (320, 240), GOLD)
        drawing = ImageDraw.Draw(image)
        for rectangle in (
            [110, 50, 140, 190],
            [140, 50, 210, 80],
            [140, 105, 190, 130],
        ):
            drawing.rectangle(rectangle, fill=EMERALD)
        st.caption("Example image shown. Upload your own image to try the transformations.")

    selected_transformations = st.multiselect(
        "Transformations (applied in order)",
        ["Rotation", "Scaling", "Reflection", "Shearing", "Translation"],
        default=["Rotation"],
        key="selected_transformations",
    )

    combined_matrix = np.eye(3)

    for kind in selected_transformations:
        transform_matrix = np.eye(3)
        st.markdown(f"**{kind}**")

        if kind == "Rotation":
            angle = st.slider(
                "Angle (counter-clockwise)",
                -180,
                180,
                30,
                key="rotation_angle",
            )
            radians = np.radians(angle)
            transform_matrix[:2, :2] = [
                [np.cos(radians), -np.sin(radians)],
                [np.sin(radians), np.cos(radians)],
            ]

        elif kind == "Scaling":
            scale_x = st.slider("Scale x", 0.1, 3.0, 1.5, key="scale_x")
            scale_y = st.slider("Scale y", 0.1, 3.0, 1.5, key="scale_y")
            transform_matrix[0, 0] = scale_x
            transform_matrix[1, 1] = scale_y

        elif kind == "Reflection":
            reflection_options = {
                "x-axis": [[1, 0], [0, -1]],
                "y-axis": [[-1, 0], [0, 1]],
                "origin": [[-1, 0], [0, -1]],
                "line y = x": [[0, 1], [1, 0]],
                "line y = -x": [[0, -1], [-1, 0]],
            }
            reflection_axis = st.selectbox(
                "Reflect across",
                list(reflection_options.keys()),
                key="reflection_axis",
            )
            transform_matrix[:2, :2] = reflection_options[reflection_axis]

        elif kind == "Shearing":
            horizontal_shear = st.slider(
                "Horizontal shear", -1.5, 1.5, 0.5, key="horizontal_shear"
            )
            vertical_shear = st.slider(
                "Vertical shear", -1.5, 1.5, 0.0, key="vertical_shear"
            )
            transform_matrix[0, 1] = horizontal_shear
            transform_matrix[1, 0] = vertical_shear

        elif kind == "Translation":
            translate_x = st.slider(
                "Translate x (right +)", -200, 200, 80, key="translate_x"
            )
            translate_y = st.slider(
                "Translate y (up +)", -200, 200, 40, key="translate_y"
            )
            transform_matrix[0, 2] = translate_x
            transform_matrix[1, 2] = translate_y

        st.latex(rf"M_{{\text{{{kind}}}}}=" + matrix_latex(transform_matrix))

        if abs(np.linalg.det(transform_matrix)) < 1e-9:
            st.warning(
                "This matrix is not invertible (determinant is zero). "
                "Please change the transformation values."
            )
            return

        combined_matrix = transform_matrix @ combined_matrix

    st.markdown("**Combined Transformation Matrix**")
    st.latex("M=" + matrix_latex(combined_matrix))

    width, height = image.size
    canvas_size = 2 * max(width, height)
    source = Image.new("RGBA", (canvas_size, canvas_size), (255, 255, 255, 0))
    source.paste(
        image,
        ((canvas_size - width) // 2, (canvas_size - height) // 2),
    )

    coordinate_matrix = np.array(
        [
            [1, 0, canvas_size / 2],
            [0, -1, canvas_size / 2],
            [0, 0, 1],
        ]
    )

    affine_transform = (
        coordinate_matrix
        @ np.linalg.inv(combined_matrix)
        @ np.linalg.inv(coordinate_matrix)
    )[:2].flatten()

    transformed_image = source.transform(
        (canvas_size, canvas_size),
        Image.Transform.AFFINE,
        tuple(affine_transform),
        resample=Image.Resampling.BICUBIC,
    )

    original_column, transformed_column = st.columns(2)
    original_column.image(image, caption="Original Image", use_container_width=True)
    transformed_column.image(
        transformed_image,
        caption="Transformed Image",
        use_container_width=True,
    )

    output_buffer = io.BytesIO()
    transformed_image.save(output_buffer, format="PNG")
    transformed_column.download_button(
        "Download Transformed PNG",
        output_buffer.getvalue(),
        "transformed.png",
        "image/png",
        key="download_transformed_image",
    )

    corners = np.array(
        [
            [-width / 2, height / 2, 1],
            [width / 2, height / 2, 1],
            [width / 2, -height / 2, 1],
            [-width / 2, -height / 2, 1],
        ]
    )
    transformed_corners = corners @ combined_matrix.T

    st.subheader("Corner Coordinates")
    st.table(
        {
            "Corner": [
                "A (top-left)",
                "B (top-right)",
                "C (bottom-right)",
                "D (bottom-left)",
            ],
            "Original": [
                f"({x:.1f}, {y:.1f})" for x, y, _ in corners
            ],
            "Transformed": [
                f"({x:.1f}, {y:.1f})"
                for x, y, _ in transformed_corners
            ],
        }
    )


# ------------------------------------------------------------
# MODULES PAGE
# ------------------------------------------------------------
def modules():
    st.title("Explore the Modules")
    st.markdown(
        """
        <div class="intro-card">
            Explore the two main topics of this project. Each module combines
            mathematical explanations, calculations, and visual demonstrations
            to help connect Linear Algebra theory with practical applications.
        </div>
        """,
        unsafe_allow_html=True,
    )

    vector_tab, transformation_tab = st.tabs(
        ["📐 Vector Operations", "🖼️ Geometric Transformations"]
    )

    with vector_tab:
        st.markdown("### 01 · Vector Operations")
        st.write(
            "A vector has both magnitude and direction. In this module, you can "
            "perform common vector calculations and view the results in 2D or 3D."
        )
        with st.expander("What can you learn in this module?"):
            st.markdown(
                "- **Addition and subtraction:** combine or compare vectors component by component.\n"
                "- **Scalar multiplication:** change a vector's magnitude using a scalar.\n"
                "- **Dot product:** calculate a scalar from two vectors.\n"
                "- **Cross product:** calculate a perpendicular vector in 3D.\n"
                "- **Magnitude:** determine the length of a vector.\n"
                "- **Angle:** find the angle between two non-zero vectors.\n"
                "- **Projection:** find the component of one vector along another."
            )
        st.divider()
        vectors()

    with transformation_tab:
        st.markdown("### 02 · Geometric Transformations")
        st.write(
            "A transformation matrix changes the position, size, orientation, "
            "or shape of a geometric object. Upload an image and experiment "
            "with the transformations below."
        )
        with st.expander("What can you learn in this module?"):
            st.markdown(
                "- **Rotation:** turn an object around the origin.\n"
                "- **Scaling:** enlarge or reduce an object.\n"
                "- **Reflection:** flip an object across a selected axis or line.\n"
                "- **Shearing:** slant an object's shape.\n"
                "- **Translation:** move an object horizontally or vertically."
            )
        st.divider()
        transformations()


# ------------------------------------------------------------
# OUR TEAM PAGE
# ------------------------------------------------------------
def make_placeholder(name):
    """Create a simple placeholder when a member photo is not available."""
    image = Image.new("RGB", (600, 750), (251, 245, 217))
    drawing = ImageDraw.Draw(image)
    drawing.rounded_rectangle(
        [35, 35, 565, 715],
        radius=28,
        fill=(170, 25, 69),
    )
    initials = "".join(part[0] for part in name.split()[:2]).upper()
    drawing.ellipse([190, 150, 410, 370], fill=(245, 232, 170))
    drawing.text((270, 225), initials, fill=(117, 16, 47), anchor="mm")
    drawing.text((300, 500), name, fill=(251, 245, 217), anchor="mm")
    return image


def team():
    st.title("Meet Our Team")
    st.markdown(
        """
        <div class="intro-card">
            We are Group 1, a team of Industrial Engineering students working
            together to present Linear Algebra concepts through an interactive
            learning application.
        </div>
        """,
        unsafe_allow_html=True,
    )

    columns = st.columns(4)

    for index, (name, student_id, role, photo_filename) in enumerate(MEMBERS):
        photo_path = os.path.join(PHOTO_DIR, photo_filename)

        if os.path.isfile(photo_path):
            try:
                member_image = ImageOps.fit(
                    ImageOps.exif_transpose(Image.open(photo_path)).convert("RGB"),
                    (600, 750),
                )
            except Exception:
                member_image = make_placeholder(name)
        else:
            member_image = make_placeholder(name)

        with columns[index]:
            st.image(member_image, use_container_width=True)
            st.markdown(
                f"""
                <div class="team-card">
                    <div class="team-name">{html.escape(name)}</div>
                    <div class="team-detail">
                        <b>Student ID:</b> {html.escape(student_id)}<br>
                        <b>Role:</b> {html.escape(role)}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )


# ------------------------------------------------------------
# FOOTER
# ------------------------------------------------------------
def footer():
    st.markdown(
        """
        <div style="
            background: linear-gradient(180deg, #AA1945, #75102F);
            color: #FBF5D9;
            padding: 32px 5%;
            margin-top: 48px;
            border-top: 3px solid #F5E8AA;
            border-radius: 10px 10px 0 0;
        ">
            <div style="font-family: Georgia, serif; font-size: 1.7rem; font-weight: bold;">
                Group 2 · Linear Algebra
            </div>
            <p>Vectors, matrices, and geometric transformations — made interactive.</p>
            <hr style="border-color: rgba(245,232,170,.4);">
            <small>© 2026 Group 2 Linear Algebra. All rights reserved.</small>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ------------------------------------------------------------
# APP NAVIGATION
# ------------------------------------------------------------
page = st.navigation(
    [
        st.Page(home, title="Home", default=True),
        st.Page(about, title="About"),
        st.Page(modules, title="Modules"),
        st.Page(team, title="Our Team"),
    ],
    position="top",
)

page.run()
footer()
