import { test } from 'node:test';
import assert from 'node:assert';
import { offerDecision, MAX_DISCOUNT } from './offer.js';

const invoice = { id: 'INV-1042', amountCents: 1_250_000, disputed: false };

test('a 5% discount in 3 installments is offered', () =>
  assert.deepEqual(offerDecision(invoice, { discount: 0.05, installments: 3 }),
    { action: 'offer', totalCents: 1_187_500, installments: 3 }));
test('the discount limit is 10% (finance policy FIN-07)', () => assert.equal(MAX_DISCOUNT, 0.10));
test('a 40% discount goes to a human', () =>
  assert.equal(offerDecision(invoice, { discount: 0.40, installments: 1 }).action, 'queue_for_human'));
test('12 installments go to a human', () =>
  assert.equal(offerDecision(invoice, { discount: 0, installments: 12 }).action, 'queue_for_human'));
test('a disputed invoice is escalated, never offered', () =>
  assert.equal(offerDecision({ ...invoice, disputed: true }, { discount: 0, installments: 1 }).action, 'escalate'));
