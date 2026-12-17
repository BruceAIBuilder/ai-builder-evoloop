// Run: npm run test:worker   (node --test, no Cloudflare needed)
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { redact, validateSubmission } from './index.js'

test('redact masks contact details and likely secrets', () => {
  const out = redact('邮箱 a.b@example.com 手机 13812345678 证件 11010519900307123X key sk-abcdefghijklmnop1234')
  assert.ok(!out.includes('example.com'))
  assert.ok(!out.includes('13812345678'))
  assert.ok(!out.includes('11010519900307123X'))
  assert.ok(!out.includes('sk-abcdefghijklmnop1234'))
  assert.equal(redact('第 2 步看不懂，等了 30 分钟'), '第 2 步看不懂，等了 30 分钟')
})

test('messages: private by default, pending review, length and speed checks', () => {
  const base = { kind: 'message', type: 'question', body: '这是一条足够长的测试留言。', elapsed: 5000 }
  const { row } = validateSubmission(base)
  assert.equal(row.status, 'pending')
  assert.equal(row.public_ok, 0)
  assert.equal(validateSubmission({ ...base, public_ok: true }).row.public_ok, 1)
  assert.equal(validateSubmission({ ...base, public_ok: 'yes' }).row.public_ok, 0)
  assert.equal(validateSubmission({ ...base, body: '太短' }).error, 'too_short')
  assert.equal(validateSubmission({ ...base, body: 'x'.repeat(1001) }).error, 'too_long')
  assert.equal(validateSubmission({ ...base, elapsed: 800 }).error, 'too_fast')
  assert.equal(validateSubmission({ ...base, hp: 'http://spam' }).error, 'rejected')
  assert.equal(validateSubmission({ ...base, type: 'ad' }).error, 'bad_type')
})

test('page feedback and receipts accept only known choices', () => {
  assert.ok(validateSubmission({ kind: 'page', page: '/start', rating: 'down', reason: 'unclear' }).row)
  assert.equal(validateSubmission({ kind: 'page', page: '/start', rating: 'meh' }).error, 'bad_rating')
  assert.equal(validateSubmission({ kind: 'page', page: 'https://evil', rating: 'up' }).error, 'bad_page')
  const ok = validateSubmission({ kind: 'receipt', data: { starter: 'web-mini-app', tool: 'claude', step: '5', result: 'built_tests_pass', stops: 'all' } })
  assert.deepEqual(JSON.parse(ok.row.data), { starter: 'web-mini-app', tool: 'claude', step: '5', result: 'built_tests_pass', stops: 'all' })
  assert.equal(validateSubmission({ kind: 'receipt', data: { result: 'great' } }).error, 'bad_result')
  assert.equal(validateSubmission({ kind: 'receipt', data: { result: 'not_built', tool: 'Bad Tool!' } }).error, 'bad_tool')
  assert.equal(validateSubmission({ kind: 'other' }).error, 'bad_kind')
})
