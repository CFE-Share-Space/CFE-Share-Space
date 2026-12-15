import { origin, type Config } from './core.ts';
const key = 'cfe-oauth';
const stateKey = 'cfe-state';
// Public-client implicit redirect flow from the Cosmic Canvas reference.
// Tokens stay in this tab; passwords are entered only on Zooniverse.
export function token(): string {
  try {
    const saved = JSON.parse(sessionStorage.getItem(key) || 'null');
    if (saved && typeof saved.token === 'string' && saved.expires > Date.now()) return saved.token;
  } catch { /* Discard invalid or expired local state. */ }
  sessionStorage.removeItem(key);
  return '';
}
export function callback() {
  const params = new URLSearchParams(location.hash.slice(1));
  if (!params.has('access_token') && !params.has('error')) return;
  let expected: { value: string; expires: number } | null = null;
  try { expected = JSON.parse(sessionStorage.getItem(stateKey) || 'null'); } catch { /* Fail closed below. */ }
  sessionStorage.removeItem(stateKey);
  history.replaceState(null, '', location.pathname + location.search);
  if (!expected || expected.expires <= Date.now() || params.get('state') !== expected.value) {
    sessionStorage.removeItem(key);
    throw new Error('Sign-in state is missing, expired, or did not match. Return to the original app tab and try again.');
  }
  if (params.has('error')) throw new Error(`Zooniverse declined sign-in (${params.get('error')}).`);
  const lifetime = Number(params.get('expires_in'));
  if (!params.get('access_token') || !Number.isFinite(lifetime) || lifetime <= 0 || params.get('token_type')?.toLowerCase() !== 'bearer') {
    throw new Error('Invalid sign-in response from Zooniverse.');
  }
  sessionStorage.setItem(key, JSON.stringify({ token: params.get('access_token'), expires: Date.now() + lifetime * 1000 }));
}
export function authorizationUrl(config: Config, state: string): string {
  if (!config.oauthClientId || !config.oauthRedirectUri) throw new Error('Configure an OAuth client ID and localhost callback URL.');
  const redirect = new URL(config.oauthRedirectUri);
  if (redirect.origin !== location.origin || redirect.pathname !== location.pathname) {
    throw new Error(`Open ${config.oauthRedirectUri} before signing in so the callback returns to this same app and tab.`);
  }
  const url = new URL(origin(config.environment) + '/oauth/authorize');
  url.search = new URLSearchParams({ response_type: 'token', client_id: config.oauthClientId, redirect_uri: config.oauthRedirectUri, scope: config.oauthScope, state }).toString();
  return url.toString();
}
export function login(config: Config) {
  const state = crypto.randomUUID();
  const url = authorizationUrl(config, state);
  sessionStorage.setItem(stateKey, JSON.stringify({ value: state, expires: Date.now() + 10 * 60 * 1000 }));
  location.assign(url);
}
export function logout() { sessionStorage.removeItem(key); sessionStorage.removeItem(stateKey); location.reload(); }
