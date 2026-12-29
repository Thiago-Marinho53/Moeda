import pandas as pd
import scipy
import streamlit as st
import time

if 'experiment_no' not in st.session_state:
    st.session_state['experiment_no'] = 0

if 'df_experiment_results' not in st.session_state:
    st.session_state['df_experiment_results'] = pd.DataFrame(columns=['no', 'iterations', 'mean'])

st.header('Jogando uma moeda')

chart_placeholder = st.empty()
dados = [0.5]
chart_placeholder.line_chart(dados)

def toss_coin(n):
    trial_outcomes = scipy.stats.bernoulli.rvs(p = 0.5, size = n)

    mean = None
    outcome_no = 0
    outcome_1_count = 0

    for r in trial_outcomes:
        outcome_no +=1
        if r == 1:
            outcome_1_count += 1
        mean = outcome_1_count / outcome_no

        
        dados.append(mean)
        chart_placeholder.line_chart(dados)
        time.sleep(0.05)

    return mean


number_of_trials = st.slider('número de tentativas', 1, 1000, 10)
start_button = st.button('Executar')

if start_button:
    st.write(f'Executando o experimento de {number_of_trials} tentativas.')
    mean = toss_coin(number_of_trials)

st.write('Ainda não é um aplicativo funcional. Em construção.')