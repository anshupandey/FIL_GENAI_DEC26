# Facilitator notes for D9 (do not distribute)

Planted defects
- Four instruments have no issuer in the master: HRX100284, HRX100340, HRX100396, HRX100494. Their fact sheets do state the issuer, which Notebook 2.6 recovers.
- Three positions reference instruments that are not in the master (HRX999001, HRX999002).
- Two clients have their risk profile keyed in a different case, one with a trailing space.
- `asset_class` uses several labels for the same product type; `product_taxonomy.csv` reconciles them.

Planted findings
- Direct rating breaches: five clients. Complex products held by clients not allowed them: four clients.
- Hidden exposure: the structured note HRX100375 sits inside the Cautious Managed Fund, which sits inside the Multi-Manager Portfolio. The private credit fund HRX100431 sits inside the Diversified Alternatives Fund, which also sits inside the Multi-Manager Portfolio.
- Issuer hierarchy is three levels deep in two places (Harrowgate Lending under Northmere Capital under Northmere Group; Lumen Ostrava Finance under Ostrava Pacific Energy under Ostrava Pacific).

Question categories and what each tests
- direct: answerable with table joins. Both agents should do well.
- look_through: needs fund-in-fund traversal.
- issuer_group: needs the issuer hierarchy.
- vocabulary: the question uses a synonym that is not the label in the data.
- hierarchy: the question names a parent category.
- impact: a what-if on a rating.
- not_recorded: the correct answer is that the data does not say.

Gold answers were computed by the generator, independently of the notebook code.
