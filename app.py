"""Streamlit dashboard for the Smart Traffic Queue Analyzer."""

import streamlit as st

from calculations import peak_point, queue_rate, queue_size, traffic_status
from data_manager import build_simulation_data, dataframe_to_csv
from visualization import build_queue_chart

st.set_page_config(
    page_title="Smart Traffic Queue Analyzer",
    page_icon="🚦",
    layout="wide",
)

st.title("🚦 Smart Traffic Queue Analyzer")
st.caption("A calculus-based educational simulation of a changing traffic queue.")

with st.sidebar:
    st.header("Simulation controls")
    selected_time = st.slider(
        "Select time (minutes)",
        min_value=0.0,
        max_value=6.0,
        value=4.0,
        step=0.1,
    )
    alert_limit = st.number_input(
        "Queue alert threshold (vehicles)",
        min_value=1,
        max_value=100,
        value=28,
        step=1,
    )

queue = queue_size(selected_time)
rate = queue_rate(selected_time)
status = traffic_status(selected_time)
peak_time, peak_queue = peak_point()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Estimated queue", f"{queue:.1f} vehicles")
col2.metric("Rate of change", f"{rate:+.1f} vehicles/min")
col3.metric("Maximum queue", f"{peak_queue:.0f} vehicles")
col4.metric("Peak time", f"{peak_time:.0f} minutes")

if queue >= alert_limit:
    st.warning("The estimated queue has reached or exceeded the selected alert threshold.")
else:
    st.success("The estimated queue is below the selected alert threshold.")

st.subheader("Queue trend")
st.info(f"At minute {selected_time:.1f}, the modeled queue is **{status.lower()}**.")

st.pyplot(build_queue_chart(selected_time), use_container_width=True)

st.subheader("Simulation data")
data = build_simulation_data()
st.dataframe(data, use_container_width=True, hide_index=True)
st.download_button(
    "Download data as CSV",
    data=dataframe_to_csv(data),
    file_name="traffic_queue_simulation.csv",
    mime="text/csv",
)

with st.expander("How does calculus power this project?"):
    st.markdown(
        r"""
        **Queue model**

        $$y=-1.5x^2+12x+8$$

        **First derivative**

        $$y'=-3x+12$$

        The derivative describes how quickly the estimated queue is changing.
        A positive value means the queue is increasing; a negative value means
        it is decreasing. When the derivative is zero, the model reaches its
        maximum point.

        $$-3x+12=0 \Rightarrow x=4$$

        Substituting gives a maximum modeled queue of 32 vehicles.
        """
    )

with st.expander("Model assumptions and limitations"):
    st.write(
        "This is a classroom mathematical simulation using a given quadratic "
        "equation. It does not receive live camera or sensor data, predict real "
        "road conditions, or control traffic lights. Real traffic analysis would "
        "require validated data and a more complete model."
    )

st.divider()
st.caption("Calculus Project | Smart Traffic Queue Analyzer | Educational simulation only")
