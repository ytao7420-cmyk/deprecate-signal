# DeprecateSignal

A GenLayer Intelligent Contract that settles deprecation claims against changelogs by GenLayer consensus (SUPPORTED / CONTRADICTED / UNCLEAR).

The stored verdict is the comparative consensus result from `gl.eq_principle.prompt_comparative` after validators fetch live https pages with `web.render` and decide with `exec_prompt`. The contract does not map claim wording or URLs to an outcome.

## Live deployment (Studionet, chain 61999)

- Contract: [`0x6c325F1eAfF32e3f4f47A25866d4330427177D96`](https://explorer-studio.genlayer.com/address/0x6c325F1eAfF32e3f4f47A25866d4330427177D96)
- Deploy transaction: [`0xe0102a5e9d29e678b7c8f7389aed922844d18da38ed638b17aad8ab23584b70a`](https://explorer-studio.genlayer.com/tx/0xe0102a5e9d29e678b7c8f7389aed922844d18da38ed638b17aad8ab23584b70a) — `FINALIZED`, `MAJORITY_AGREE`, leader execution `SUCCESS`
- Deployer: `0xcd1DabF73cC80EDeE8BA664c34A5d636b6e407f9`
- Contract source SHA-256: `e4e07a1222c8f4a088b278134c74ce1d996fa89682aa76468b5f4430eafbc25e`
- RPC: `https://studio.genlayer.com/api`
- Explorer: https://explorer-studio.genlayer.com
- Source: https://github.com/ytao7420-cmyk/deprecate-signal

Verified on-chain read-back after the consensus writes finalized:

| Case | Verdict | Consensus write | Status |
| --- | --- | --- | --- |
| `ds-1` | `SUPPORTED` | [`0x410870dc…`](https://explorer-studio.genlayer.com/tx/0x410870dc03603173f71c8a383d52bf70b0029ed6babcf8bea1065026b22760b2) | `FINALIZED` / `MAJORITY_AGREE` / leader `SUCCESS` |
| `ds-2` | `CONTRADICTED` | [`0x0dbedea9…`](https://explorer-studio.genlayer.com/tx/0x0dbedea95ca49ac99a2d6e2b36c2281e094b3a7d8be7864449483ac89e7de921) | `FINALIZED` / `MAJORITY_AGREE` / leader `SUCCESS` |

## Reproduce tests

```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

## Disclaimer

Evidence reading of a public changelog only. Not a migration guide.
