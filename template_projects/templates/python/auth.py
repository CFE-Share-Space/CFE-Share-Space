"""Tested local public-client OAuth and the optional server code-exchange flow."""
import secrets
import time
from urllib.parse import urlencode
import streamlit as st
import requests
from core import origin
from oauth_bridge import Bridge


@st.cache_resource
def callback_bridge():
    return Bridge()


def authenticate_local(config):
    if config["environment"] != "production" or config["oauthRedirectUri"] != "http://localhost:3002/":
        st.error("Local OAuth requires production and the exact callback http://localhost:3002/.")
        return
    state = st.session_state
    if state.get('token_expires', 0) <= time.time():
        state.pop('token', None)
    if state.get('token'):
        st.caption('Signed in with Zooniverse')
        if st.button('Sign out'):
            for key in ('token', 'token_expires', 'subject', 'answer', 'started', 'oauth_state'):
                state.pop(key, None)
            state.answer_generation = state.get('answer_generation', 0) + 1
            st.rerun()
        return
    if not config['oauthClientId']:
        st.caption('Anonymous — optional OAuth has not been configured')
        return
    try:
        bridge = callback_bridge()
    except OSError:
        st.error('OAuth callback port 3002 is occupied. Stop the other app using that port before signing in.')
        return
    if 'oauth_state' not in state or time.time()-state.get('oauth_created', 0) > 600:
        state.oauth_state = secrets.token_urlsafe(32)
        state.oauth_created = time.time()
        bridge.register(state.oauth_state)
    query = urlencode({'response_type': 'token', 'client_id': config['oauthClientId'],
                       'redirect_uri': config['oauthRedirectUri'], 'scope': config['oauthScope'],
                       'state': state.oauth_state})
    st.link_button('Sign in with Zooniverse', origin(config['environment'])+'/oauth/authorize?'+query)
    await_sign_in(bridge)


@st.fragment(run_every=1)
def await_sign_in(bridge):
    state = st.session_state
    if not state.get('oauth_state'):
        return
    result = bridge.consume(state.oauth_state)
    if result:
        state.update(result)
        for key in ('subject', 'answer', 'started', 'oauth_state', 'oauth_created'):
            state.pop(key, None)
        state.answer_generation = state.get('answer_generation', 0) + 1
        st.rerun(scope='app')


def authenticate(config):
    flow = config.get("oauthFlow", "authorization-code")
    if flow == "implicit-localhost":
        authenticate_local(config)
    elif flow == "authorization-code":
        authenticate_code(config)
    else:
        st.error("oauthFlow must be implicit-localhost or authorization-code")


def authenticate_code(config):
    state = st.session_state
    if state.get("token_expires", 0) <= time.time():
        state.pop("token", None)
    if "code" in st.query_params or "error" in st.query_params:
        code = st.query_params.get("code")
        returned = st.query_params.get("state", "")
        expected = state.pop("oauth_state", "")
        created = state.pop("oauth_created", 0)
        st.query_params.clear()
        if not expected or not secrets.compare_digest(returned, expected) or time.time() - created > 600:
            st.error("Sign-in state expired or browser session changed. Return to the original tab and try again.")
            return
        if not code:
            st.error("Zooniverse declined sign-in.")
            return
        try:
            response = requests.post(origin(config["environment"]) + "/oauth/token", data={
                "grant_type": "authorization_code", "client_id": config["oauthClientId"],
                "client_secret": st.secrets["zooniverse"]["client_secret"],
                "redirect_uri": config["oauthRedirectUri"], "code": code}, timeout=20)
            response.raise_for_status()
            data = response.json()
            state.token = data["access_token"]
            state.token_expires = time.time() + int(data["expires_in"])
            state.pop("subject", None)
            state.pop("started", None)
            state.answer_generation = state.get("answer_generation", 0) + 1
            st.rerun()
        except (requests.RequestException, KeyError, ValueError):
            st.error("Sign-in exchange failed. Check server OAuth configuration and try again.")
    if state.get("token"):
        st.caption("Signed in with Zooniverse")
        if st.button("Sign out"):
            for key in ("token", "token_expires", "subject", "answer"):
                state.pop(key, None)
            state.answer_generation = state.get("answer_generation", 0) + 1
            st.rerun()
    elif config["oauthClientId"] and config["oauthRedirectUri"]:
        if "oauth_state" not in state or time.time() - state.get("oauth_created", 0) > 600:
            state.oauth_state = secrets.token_urlsafe(32)
            state.oauth_created = time.time()
        query = urlencode({"response_type": "code", "client_id": config["oauthClientId"],
                           "redirect_uri": config["oauthRedirectUri"], "scope": config["oauthScope"],
                           "state": state.oauth_state})
        st.link_button("Sign in with Zooniverse", origin(config["environment"]) + "/oauth/authorize?" + query)
        st.caption("Keep this tab open; complete sign-in in the linked tab.")
    else:
        st.caption("Anonymous — optional OAuth has not been configured")
