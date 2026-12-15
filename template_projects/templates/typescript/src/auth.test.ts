import { test } from 'node:test';
import { strict as assert } from 'node:assert';
import { authorizationUrl, callback, token, logout } from './auth.ts';
import type { Config } from './core.ts';
const data = new Map<string, string>();
Object.defineProperty(globalThis, 'sessionStorage', { value: {
  getItem: (key: string) => data.get(key) ?? null,
  setItem: (key: string, value: string) => data.set(key, value),
  removeItem: (key: string) => data.delete(key)
} });
const loc = { hash: '', pathname: '/', search: '', origin: 'http://localhost:3002', reload() {} };
Object.defineProperty(globalThis, 'location', { value: loc });
let cleanUrl = '';
Object.defineProperty(globalThis, 'history', { value: { replaceState: (_a: unknown, _b: string, url: string) => { cleanUrl = url; } } });
const config = { environment: 'production', oauthClientId: 'fixture-client', oauthRedirectUri: 'http://localhost:3002/', oauthScope: 'public' } as Config;
function response(state = 'expected') {
  data.clear();
  data.set('cfe-state', JSON.stringify({ value: 'expected', expires: Date.now() + 60000 }));
  loc.hash = `#access_token=fixture-token&token_type=bearer&expires_in=3600&state=${state}`;
}
test('authorize request uses Zooniverse, implicit grant and exact localhost callback; wrong origin fails before redirect', () => {
  const url = new URL(authorizationUrl(config, 'fixture-state'));
  assert.equal(url.origin, 'https://panoptes.zooniverse.org');
  assert.equal(url.searchParams.get('response_type'), 'token');
  assert.equal(url.searchParams.get('redirect_uri'), config.oauthRedirectUri);
  assert.equal(url.searchParams.get('state'), 'fixture-state');
  assert.throws(() => authorizationUrl({ ...config, oauthRedirectUri: 'http://127.0.0.1:3002/' }, 'state'), /same app/);
});
test('valid callback removes URL token, consumes state and retains token only in tab storage', () => {
  response(); callback();
  assert.equal(cleanUrl, '/');
  assert.equal(data.has('cfe-state'), false);
  assert.equal(token(), 'fixture-token');
  logout(); assert.equal(token(), '');
});
test('mismatched, missing and expired state reject token injection', () => {
  response('wrong'); assert.throws(callback, /state/); assert.equal(token(), '');
  response(); data.delete('cfe-state'); assert.throws(callback, /state/);
  response(); data.set('cfe-state', JSON.stringify({ value: 'expected', expires: 1 })); assert.throws(callback, /expired/);
});
test('denial and invalid token responses do not create a session', () => {
  response(); loc.hash = '#error=access_denied&state=expected'; assert.throws(callback, /declined/);
  assert.equal(token(), '');
  response(); loc.hash = loc.hash.replace('expires_in=3600', 'expires_in=0'); assert.throws(callback, /Invalid/);
  assert.equal(token(), '');
});
test('corrupt and expired saved sessions are discarded', () => {
  data.set('cfe-oauth', '{broken'); assert.equal(token(), '');
  data.set('cfe-oauth', JSON.stringify({ token: 'expired', expires: 1 })); assert.equal(token(), '');
});
