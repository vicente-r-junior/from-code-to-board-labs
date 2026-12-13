// Payment-plan offer for an overdue invoice. Toy data; money is integer cents.
// Policy: up to 10% discount and 6 installments without approval. More than that goes to a human.
// A disputed invoice never gets an offer: it is escalated.
export const MAX_DISCOUNT = 0.10;
export const MAX_INSTALLMENTS = 6;

export const offerDecision = (invoice, ask) => {
  if (invoice.disputed) return { action: 'escalate', reason: 'disputed' };
  if (ask.discount > MAX_DISCOUNT || ask.installments > MAX_INSTALLMENTS) {
    return { action: 'queue_for_human', reason: 'outside policy' };
  }
  const totalCents = Math.round(invoice.amountCents * (1 - ask.discount));
  return { action: 'offer', totalCents, installments: ask.installments };
};
