# Responsible AI Review Log

This document records human review of AI-generated network diagnoses in the NetSage AI project. The purpose of the review is to ensure that AI suggestions are verified before they are used for network troubleshooting.

## Review 1 – DHCP / Default Gateway
**AI Response:** Incorrect or missing default gateway  
**Human Review:** The evidence indicated that the DHCP server or DHCP relay was unreachable rather than a gateway configuration problem.  
**Correction:** DHCP server unreachable or DHCP relay missing  
**Reason:** The diagnosis was corrected based on the network evidence and expected behavior.

## Review 2 – Switch Access Port
**AI Response:** Switch access port Fa0/2 is shut down  
**Human Review:** The AI diagnosis was too specific because the evidence did not confirm the exact interface number.  
**Correction:** Switch access port is shut down  
**Reason:** AI should not invent interface names or device details that are not present in the evidence.

## Review 3 – Default Gateway
**AI Response:** Incorrect or missing default gateway  
**Human Review:** The evidence showed that the client received an IP address but had no valid default gateway.  
**Correction:** Default gateway missing in DHCP pool  
**Reason:** The corrected diagnosis identifies the configuration source more precisely.

## Review 4 – Evidence-Based Diagnosis
**AI Response:** A diagnosis containing network details not explicitly supported by the supplied evidence.  
**Human Review:** Unsupported details were removed.  
**Correction:** Diagnosis was limited to the fault supported by the provided network evidence.  
**Reason:** AI-generated troubleshooting must not invent IP addresses, interfaces, commands, or device states.

## Review 5 – Safe Corrective Action
**AI Response:** Suggested configuration changes before sufficient verification.  
**Human Review:** The response was revised to perform verification before changing the network configuration.  
**Correction:** Verify the suspected fault first, apply the minimum necessary change, and verify connectivity afterward.  
**Reason:** Network troubleshooting should prefer safe and reversible actions and keep a human reviewer in control.

## Responsible AI Principles Applied

- Human-in-the-loop validation
- Evidence-based diagnosis
- No invented network information
- Verification before configuration changes
- Safe and reversible corrective actions
- Human approval of AI-generated recommendations

## Conclusion

The NetSage AI system uses AI as a troubleshooting assistant rather than an autonomous decision-maker. AI-generated diagnoses are reviewed against network evidence, and human validation is used to accept, correct, or reject recommendations before action is taken.