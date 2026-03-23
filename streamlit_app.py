import streamlit as st
from openai import OpenAI

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

debater1="Long Aotian"
debater2="Fang Yuan"
debater3="Zhao Changqing"
debater4="Yan Wushuang"
debater5="Liu Ruyan"
debater6="Bai Ningbing"
debater7="Xiao Longnv"
debater8="Chun Wumian"
debater9="XIER"
debater10="WENDY"

if "round" not in st.session_state:
    st.session_state.round = 0

if st.session_state.round ==0 :
    topic=st.text_input("What kind of topic do you want to talk about?")
    positiveside=st.text_input("What kind of topic do you want positive side talk about?")
    negativeside=st.text_input("What kind of topic do you want negative side talk about?")


    positive=f""" {debater1},{debater2},{debater3},and{debater4} should make claims based on{positiveside}
    """
    negative=f""" {debater5},{debater6},{debater7},and{debater8} should make claims based on{negativeside}
    """



    if st.button("generate"):
        if not topic or not positiveside or not negativeside:
            st.warning("Enter all the thing")
        else:
            st.session_state.topic = topic
            st.session_state.positiveside = positiveside
            st.session_state.negativeside = negativeside
            st.session_state.round = 0
            st.session_state.chat_history_positive = []
            st.session_state.chat_history_negative = []
            st.session_state.vote_side = ""
            st.session_state.round +=1


if st.session_state.round == 1: 
    st.title("round 1, argument")
    col1, col2= st.columns(2)
    Positive_side1=f""" You are the first debater{debater1} on the affirmative side; you need to establish your argument based on the {st.session_state.positiveside}.
    Rules:
        This part should be very Accurate and comprehensive 
        It should only about argument
        please write it shorter than 400 words
    """
    response_debater1=[
        {"role": "system", "content": Positive_side1},
        {"role": "user", "content": f"Give your opening statement on: {topic}.your idea:{st.session_state.positiveside}"}
    ]
    
    response_P1 = client.chat.completions.create(
    model="gpt-4o",
    messages=response_debater1
    )

    messageP1 = response_P1.choices[0].message.content
    with col1: 
        st.write(f"{debater1}Positive argument: {messageP1}") 
        st.session_state.chat_history_positive.append({"role": "assistant", "content": messageP1})
    
    Negative_side1 =f"""You are the first debater{debater5} on the Opposite side; you need to establish your argument based on the {st.session_state.negativeside}.
    Rules:
        This part should be very Accurate and comprehensive
        It is only about ARGUMENT!
        please write it less than 400 words
    """
    response_debater5=[
    {"role": "system", "content": Negative_side1},
    {"role": "user", "content": f"Give your opening statement on: {topic}.your idea:{st.session_state.negativeside}"}
    ]
    response_P2 = client.chat.completions.create(
    model="gpt-4o",
    messages=response_debater5
    )

    messageP2 = response_P2.choices[0].message.content
    st.write()
    with col2:
        st.write(f"{debater5}negative argument: {messageP2}")

    st.session_state.chat_history_negative.append({"role": "assistant", "content": messageP2})

    st.session_state.round=st.session_state.round+1

if st.session_state.round == 2:
    st.title("round 2, rebut1")
    col1, col2= st.columns(2)
    Positive_side2=f""" You are the second debater{debater2} on the affirmative side; Yor topic is{st.session_state.positiveside}you need to rebut this {st.session_state.chat_history_negative}.
    Rules:
        This part should be very Dynamic and innovative
        It should only about rebutting.
        Makes it easier for people to empathize
        please write it less than 200 words
    """
    response_debater2=[
    {"role": "system", "content": Positive_side2},
    {"role": "user", "content": f"Give your opening statement on: {topic}.your idea:{st.session_state.positiveside},you should rebut statement:{st.session_state.chat_history_negative}"}
    ]
    response_P3 = client.chat.completions.create(
    model="gpt-4o",
    messages=response_debater2
    )
    

    messageP3 = response_P3.choices[0].message.content
    st.write()
    with col1:
        st.write(f"{debater2}:Positive rebut: {messageP3}")
    st.session_state.chat_history_positive.append({"role": "assistant", "content": messageP3})
    st.write()

    Negative_side2=f""" You are the second debater{debater6} on the Opposite side; Yor topic is{st.session_state.negativeside}you need to rebut this {st.session_state.chat_history_positive}.
    Rules:
        This part should be very Dynamic and innovative 
        It should only about rebutting.
        Makes it easier for people to empathize
        please write it less than 200 words
    """
    response_debater6=[
    {"role": "system", "content": Negative_side2},
    {"role": "user", "content": f"Give your opening statement on: {topic}.your idea:{st.session_state.negativeside},you should rebut statement:{st.session_state.chat_history_positive}"}
    ]
    response_P4 = client.chat.completions.create(
    model="gpt-4o",
    messages=response_debater6
    )

    messageP4 = response_P4.choices[0].message.content
    st.write()
    with col2:
        st.write(f"{debater6}:Positive rebut: {messageP4}")
    st.session_state.chat_history_negative.append({"role": "assistant", "content": messageP4})
    st.write()
    st.session_state.round=st.session_state.round+1

if st.session_state.round == 3:
    st.title("round 3, rebut2")
    col1, col2= st.columns(2)
    Positive_side3=f""" You are the third debater{debater3} on the affirmative side; Yor topic is{st.session_state.positiveside}you need to rebut this {st.session_state.chat_history_negative}.
    Rules:
        This part should be very Dynamic and innovative
        It should only about rebutting.
        Makes it easier for people to empathize
        please write it less than 200 words
    """
    response_debater3=[
    {"role": "system", "content": Positive_side3},
    {"role": "user", "content": f"Give your opening statement on: {topic}.your idea:{st.session_state.positiveside},you should rebut statement:{st.session_state.chat_history_negative}"}
    ]
    response_P5 = client.chat.completions.create(
    model="gpt-4o",
    messages=response_debater3
    )

    messageP5 = response_P5.choices[0].message.content
    st.write()
    with col1:
        st.write(f"{debater3}:Positive rebut: {messageP5}")
    st.session_state.chat_history_positive.append({"role": "assistant", "content": messageP5})
    st.write()


    Negative_side3=f""" You are the third debater{debater7} on the Opposite side; Yor topic is{st.session_state.negativeside}you need to rebut this {st.session_state.chat_history_positive}.
    Rules:
        This part should be very Dynamic and innovative
        It should only about rebutting.
        Makes it easier for people to empathize
        please write it less than 200 words
    """
    response_debater7=[
    {"role": "system", "content": Negative_side3},
    {"role": "user", "content": f"Give your opening statement on: {topic}.your idea:{st.session_state.negativeside},you should rebut statement:{st.session_state.chat_history_positive}"}
    ]
    response_P6 = client.chat.completions.create(
    model="gpt-4o",
    messages=response_debater7
    )

    messageP6 = response_P6.choices[0].message.content
    st.write()
    with col2:
        st.write(f"{debater7}:Positive rebut: {messageP6}")
    st.session_state.chat_history_negative.append({"role": "assistant", "content": messageP6})
    st.write()
    st.session_state.round=st.session_state.round+1

if st.session_state.round ==4:
    st.title("round 4, rebut3")
    col1, col2= st.columns(2)
    Positive_side4=f""" You are the fourth debater{debater4} on the affirmative side; Yor topic is{st.session_state.positiveside}you need to rebut this {st.session_state.chat_history_negative}.
    Rules:
        This part should be very Dynamic and innovative
        Makes it easier for people to empathize
        It should only about rebutting.
        please write it less than 200 words
    """
    response_debater4=[
    {"role": "system", "content": Positive_side4},
    {"role": "user", "content": f"Give your opening statement on: {topic}.your idea:{st.session_state.positiveside},you should rebut statement:{st.session_state.chat_history_negative}"}
    ]
    response_P7 = client.chat.completions.create(
    model="gpt-4o",
    messages=response_debater4
    )

    messageP7 = response_P7.choices[0].message.content
    st.write()
    with col1:
        st.write(f"{debater4}:Positive rebut: {messageP7}")
    st.session_state.chat_history_positive.append({"role": "assistant", "content": messageP7})
    st.write()


    Negative_side4=f""" You are the fourth debater{debater8} on the Opposite side; Yor topic is{st.session_state.negativeside}you need to rebut this {st.session_state.chat_history_positive}.
    Rules:
        This part should be very Dynamic and innovative
        Makes it easier for people to empathize
        It should only about rebutting.
        please write it less than 200 words
    """
    response_debater8=[
    {"role": "system", "content": Negative_side4},
    {"role": "user", "content": f"Give your opening statement on: {topic}.your idea:{st.session_state.negativeside},you should rebut statement:{st.session_state.chat_history_positive}"}
    ]
    response_P8 = client.chat.completions.create(
    model="gpt-4o",
    messages=response_debater8
    )

    messageP8 = response_P8.choices[0].message.content
    st.write()
    with col2:
        st.write(f"{debater8}:Positive rebut: {messageP8}")
    st.session_state.chat_history_negative.append({"role": "assistant", "content": messageP8})
    st.write()
    st.session_state.round=st.session_state.round+1

if st.session_state.round==5:
    st.title("round 5, Conclusion")
    col1, col2= st.columns(2)
    Positive_side5=f""" You are the fivth debater{debater9} on the affirmative side; Yor topic is{st.session_state.positiveside}. You should write the Conclusion base on {st.session_state.chat_history_positive}.
    Rules:
        This part should be very Accurate and comprehensive 
        It should only about Conclusion.
        Inspiring and expressive of viewpoints
        please write it less than 200 words
    """
    response_debater9=[
    {"role": "system", "content": Positive_side5},
    {"role": "user", "content": f"Give your opening statement on: {topic}.your idea:{st.session_state.positiveside},you should write a conclusion base on this context:{st.session_state.chat_history_positive}"}
    ]
    response_P9 = client.chat.completions.create(
    model="gpt-4o",
    messages=response_debater9
    )

    messageP9 = response_P9.choices[0].message.content
    st.write()
    with col1:
        st.write(f"{debater9}:Positive rebut: {messageP9}")
    st.session_state.chat_history_positive.append({"role": "assistant", "content": messageP9})
    st.write()


    Negative_side5=f""" You are the fivth debater{debater10} on the Opposite side; Yor topic is{st.session_state.negativeside}you need to write a conclsion basing on this {st.session_state.chat_history_negative}.
    Rules:
        This part should be very Accurate and comprehensive 
        It should only about conclusion.
        Inspiring and expressive of viewpoints
        please write it less than 200 words
    """
    response_debater10=[
    {"role": "system", "content": Negative_side5},
    {"role": "user", "content": f"Give your opening statement on: {topic}.your idea:{st.session_state.negativeside},you should make a conclusion base on this  statement:{st.session_state.chat_history_negative}"}
    ]
    response_P10 = client.chat.completions.create(
    model="gpt-4o",
    messages=response_debater10
    )

    messageP10 = response_P10.choices[0].message.content
    st.write()
    with col2:
        st.write(f"{debater10}:Positive rebut: {messageP10}")
    st.session_state.chat_history_negative.append({"role": "assistant", "content": messageP10})
    st.write()
    st.session_state.round=st.session_state.round+1

if st.session_state.round == 6:
    I=st.text_input("Which side do you like most?(Positive/Nagetive)")
    if st.button("vote"):
        if not I:
            st.warning("Enter a side")
        else : 
            st.write(f"{I} win!!!")
            st.session_state.round=st.session_state.round+1

if st.session_state.round == 7:

    if st.button("Quit"):
        st.stop()
        
    else:
        st.session_state.round = 0















