# AnonHelp - Receive professional help on demand

<i> This project has been initiated as part of a scholarship volunteering effort.</i>

[NOTE: early ver., may not be up to date when project moves internally]

## Background

Social ostracism has been a long-standing issue, mostly among children.<br>
Consequences include social anxiety, depression, and worse [[1]](https://www.semanticscholar.org/paper/Effects-of-Bullying-Forms-on-Adolescent-Mental-and-Man-Liu/2f9c4aa70dba4cfa3f91602d5c72175de909e601]), sometimes with long-term effects[[2]](https://www.semanticscholar.org/paper/Long-term-Consequences-of-Bullying-Victimization-Koeppel-Bouffard/c87d34605a5d9463690ab59e1b24e27f58e5c865).<br>
This project aims to provide a platform for children to receive professional help on demand.

## Intended use

Childrens' public institutions may offer this service.<br>
A publicly available link will connect to this service, generating a unique anonymous identifier and begin chat.
At the other end of the line will be trusted mental health professionals.<br>
Chat will consist of two options: a live chat or asynchronous texting.

## Technicals

### Roles

The system is built around two roles managed by a server:
- Operator: the mental health professional.
- User: the child who chosse to reach out.
- Another node to consider is the server which manages connection and internal requirements.

### Set up

1. Server: blah

- Live chat:
  2. three options (will be) available with launch: server, (routing connections), user (child), operator (health professional).<br>
  3. First a server has to be running (may be offered by 1st-party).<br>
  4. From there both operators and users may initiate the connection.<br>
  5. When both are connected, a chat will begin.
- Asynchronous texting:

### Implementation

The solution is a modular application consisting of:
1. API offering functionality via internal packages
2. Accessible interface(s) to make use of it.

tech (to be) used:
  - python (backend)
  - fastapi (API framework)
  - react (frontend interface)
  - socket.io(?)
  - docker (deployment)
  - http sockets
  - threading

### todo

- IRL framework:
    - QRs
- backend:
  - live chat:
    - g
  - async chat:
    - r
- frontend:
  - landing splash
  - chat
  - options: police, 105/6, preferred lang, end chat

## Legal

later...
