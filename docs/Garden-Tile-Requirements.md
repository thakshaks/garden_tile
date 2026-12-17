# Garden Tile — Stage 1 requirements

Garden Tile helps people grow plants, share gardening ideas and connect with local growers, shops and event organisers.

## 1. Individual users

### Signing in and creating groups

- Sign in to a personal account.
- Create a group with friends, neighbours, colleagues or any mix of people.

### Sharing posts, photos and articles

- Post photos and write blogs or articles.
- Choose who sees each post. Share it with one group, several selected groups or everyone on Garden Tile.
- Forward posts and event announcements to groups you belong to.

For example, Asha can share a garden photo with her neighbours and colleagues, then publish a planting guide for everyone.

### Growing and caring for plants

- Get plant suggestions based on your location.
- See suggestions based on what nearby gardeners are growing.
- Use Plant Doctor to check a photo of a sick plant and learn what might be wrong.
- Keep a journal in My Garden to record how each plant is doing.
- Set reminders for plant care, such as watering.
- View each plant’s photos in date order to see how it has grown.

### Selling produce and inviting neighbours

- Advertise homegrown fruit and vegetables only in local groups you belong to.
- Organise a local fair or invite community members to see your garden. Keep these invitations within your community.
- Choose a ready-made invitation template and fill in the event details.

## 2. Community Accounts

An NGO or organisation can create a Community Account to share public updates.

- Publish public posts only. Everyone on Garden Tile can see them.
- Build a following. People connect with the account as followers only.

A group has members. A Community Account has followers. Following an organisation does not give someone access to a private group.

## 3. Local shops and nurseries

- Sign in to the marketplace through a separate business login.
- Local shops can advertise gardening tools, plant medicines, pesticides and other supplies.
- Nurseries can advertise their plants and seedlings.
- Garden Tile shows people ads from shops and nurseries near their location.

For example, a gardener looking for basil can see an ad from a nearby nursery selling basil seedlings.

## 4. Event organisers

- Use a Community Account to organise events and fairs and announce them in public posts.
- Share event posters with communities.
- Use a Community Account to organise and announce competitions.

### Who can see an event?

An individual can invite only their community to a garden showcase. An organiser using a Community Account publishes a public announcement. Group members can forward that public poster to their groups.

### How Garden Tile connects people, groups and services

You can manage one group and contribute to others. In this example, you run a neighbours’ group and share posts with friends and colleagues. You can also follow an organisation’s public Community Account to hear about events.

![A gardener shops locally, follows a public Community Account and belongs to three groups with different roles. Groups can follow events organised through Community Accounts.](Garden-Tile-Connections.png)

## 5. Design step 1 — Functional services and responsibilities

Garden Tile has 12 proposed services in five groups. Each service describes a job the app does. Several services can run together in the same Django application.

![Garden Tile groups its 12 services into account management, social networking, personal gardening, marketplace and events, and shared services.](Garden-Tile-Services.png)

For example, My Garden stores a watering schedule. Notifications sends the reminder when it is due.

## 5.1 Service catalogue

| ID | Service | Purpose |
| --- | --- | --- |
| S01 | Authentication | Manage sign-in for users, organisations and businesses. |
| S02 | Profile | Manage profiles and followers. |
| S03 | Groups | Manage membership and roles. |
| S04 | Content | Create posts, photos, blogs and articles. |
| S05 | Feed | Show people the content they can see. |
| S06 | Location | Find nearby growers and sellers. |
| S07 | Plant recommendations | Suggest what to grow. |
| S08 | Plant Doctor | Help identify plant health problems. |
| S09 | My Garden | Keep personal plant records. |
| S10 | Marketplace | Show produce and gardening ads. |
| S11 | Events | Organise fairs, workshops and competitions. |
| S12 | Notifications | Deliver reminders and updates. |

### Proposed additions for review

Password recovery, user preferences, invitation alerts, event updates and tools for editing ads are suggestions for review. The current marketplace covers advertising and browsing. Carts, payments and delivery management are outside this draft.

## 5.2 Accounts, groups and sharing

### S01 — Authentication

Register, sign in and sign out. Support Community Accounts and a separate marketplace login for businesses. Offer password recovery.

### S02 — Profile

Maintain personal profiles, public profiles for NGOs and organisations, and shop or nursery profiles. Manage Community Account followers and user preferences.

### S03 — Groups

Create groups with any mix of people. Invite, add or remove members. Assign administrators and contributors. Check membership separately for each group so a user can have different roles in different groups.

### S04 — Content

Publish, edit or delete your own content. Choose one group, several groups, all your groups or a global audience for each post. Forward posts and events to groups. Community Accounts can publish only public content.

### S05 — Feed

Bring together group posts, global posts, blogs, articles and updates from followed Community Accounts. Show events, competitions and relevant ads. Respect the audience chosen by the author.

### S06 — Location

Ask permission to use location. Identify nearby shops, nurseries and plants commonly grown in the area. Provide the area for plant suggestions and local ads.

### How the services work together

Groups have members. Public Community Accounts have followers. Content records the audience chosen by the author. The feed uses that choice to decide who can see a post. Location helps both plant recommendations and local ads.

## 5.3 Personal gardening, marketplace and events

### S07 — Plant recommendations

Recommend plants based on the user’s location, local growing conditions and what neighbours grow. Let the user add a suggested plant to My Garden.

### S08 — Plant Doctor

Review a photo of an unhealthy plant. Explain possible diseases and causes, suggest care steps and say when the result is uncertain.

### S09 — My Garden

Add or remove plants, keep a journal for each plant and record care activities. Upload photos and view them in date order to see growth. Set or change care reminders.

### S10 — Marketplace

Create, edit and remove ads with photos, descriptions, prices and availability. Let people browse offers. Use the seller’s account type and location to decide who can see each ad.

### S11 — Events

Create event posters and use invitation templates. Include the date, venue and organiser. Publish, forward, update or cancel event announcements. Apply the audience rules below.

### S12 — Notifications

Send plant-care reminders. Notify users about group invitations and relevant events. Alert followers to public Community Account updates. Let users choose which alerts to receive.

## 5.4 Who can see ads and events?

### Marketplace advertisements

| Seller | What they advertise | Who sees the ad |
| --- | --- | --- |
| Individual | Homegrown fruit and vegetables | Selected local groups the seller belongs to |
| Local shop | Tools, medicines, pesticides and supplies | People near the shop |
| Nursery | Plants and seedlings | People near the nursery |

### Events and invitations

| Organiser | Event examples | Audience |
| --- | --- | --- |
| Individual | Garden showcases and local fairs | Community members only |
| Community Account | Public events, fairs, workshops and competitions | Everyone on Garden Tile |

A gardener can invite a group to a private garden showcase. An organisation can publish a public workshop poster that members forward to their groups.

## 6. Design step 2 — User roles and permissions

A role describes what someone can do in a particular account or group. For example, Asha can manage her neighbourhood group and contribute to her office group using the same personal account.

| Role | What they can do | Permission limits |
| --- | --- | --- |
| Individual user | Manage a profile, publish photos and articles, browse local ads and create groups. | Choose one group, selected groups, all joined groups or everyone for each post. |
| Garden owner | Get plant suggestions, use Plant Doctor and manage journal entries, growth photos and reminders. | Only the owner can edit their garden. Sharing a photo keeps the rest of the journal private. |
| Group contributor | Post photos and articles, and forward posts and event announcements to joined groups. | Cannot manage membership or give others administrator rights. |
| Group administrator | Contribute to the group, invite or remove members and assign group roles. | These rights apply only in the group they manage. |
| Community seller | Advertise homegrown fruit and vegetables to fellow members. | Choose only local groups the seller belongs to. No public produce ads. |
| Local event host | Use an invitation template to organise a local fair or garden showcase. | Invite only members of the host’s community. |
| Community Account manager | Publish updates for an NGO or organisation and build a following. | All posts are public. People follow the account without joining a group. |
| Follower | Follow a Community Account and see its public updates. | Following gives no group membership or publishing rights on behalf of the account. |
| Event organiser | Use a Community Account to announce fairs, workshops and competitions and share posters. | Announcements stay public even when members forward them to a group. |
| Shop or nursery representative | Use the business login to advertise shop supplies or nursery plants to nearby users. | Manage only the business’s own ads. The business login gives no group administration rights. |

Proposed privacy rule — Forwarding a group post keeps its original audience. Only the author can make it public.

## 7. Design step 3 — Requirements traceability matrix

Each row matches one requirement in sections 1–4 to the service responsible for it. Supporting services help complete the task. A dash means no separate supporting service is needed for that action. Service names and codes appear in section 5.1.

R01–R14 cover individual users, R15–R16 Community Accounts, R17–R20 local shops and nurseries, and R21–R23 event organisers.

| ID | Requirement | Primary service | Supporting services |
| --- | --- | --- | --- |
| R01 | Sign in to a personal account. | S01 Authentication | — |
| R02 | Create a group with friends, neighbours, colleagues or any mix of people. | S03 Groups | S01 |
| R03 | Post photos and write blogs or articles. | S04 Content | S05 |
| R04 | Choose who sees each post. Share it with one group, several selected groups or everyone on Garden Tile. | S04 Content | S03, S05 |
| R05 | Forward posts and event announcements to groups you belong to. | S04 Content | S03, S05, S11 |
| R06 | Get plant suggestions based on your location. | S07 Plant recommendations | S06 |
| R07 | See suggestions based on what nearby gardeners are growing. | S07 Plant recommendations | S06, S09 |
| R08 | Use Plant Doctor to check a photo of a sick plant and learn what might be wrong. | S08 Plant Doctor | — |
| R09 | Keep a journal in My Garden to record how each plant is doing. | S09 My Garden | — |
| R10 | Set reminders for plant care, such as watering. | S09 My Garden | S12 |
| R11 | View each plant’s photos in date order to see how it has grown. | S09 My Garden | — |
| R12 | Advertise homegrown fruit and vegetables only in local groups you belong to. | S10 Marketplace | S03, S05 |
| R13 | Organise a local fair or invite community members to see your garden. Keep these invitations within your community. | S11 Events | S03 |
| R14 | Choose a ready-made invitation template and fill in the event details. | S11 Events | — |
| R15 | Publish public posts only. Everyone on Garden Tile can see them. | S04 Content | S02, S05 |
| R16 | Build a following. People connect with the account as followers only. | S02 Profile | — |
| R17 | Sign in to the marketplace through a separate business login. | S01 Authentication | S02 |
| R18 | Local shops can advertise gardening tools, plant medicines, pesticides and other supplies. | S10 Marketplace | S02 |
| R19 | Nurseries can advertise their plants and seedlings. | S10 Marketplace | S02 |
| R20 | Garden Tile shows people ads from shops and nurseries near their location. | S10 Marketplace | S06, S05 |
| R21 | Use a Community Account to organise events and fairs and announce them in public posts. | S11 Events | S02, S04, S05 |
| R22 | Share event posters with communities. | S04 Content | S03, S05, S11 |
| R23 | Use a Community Account to organise and announce competitions. | S11 Events | S02, S04 |

For R10, My Garden (S09) stores the watering schedule. Notifications (S12) sends the reminder when it is due.

## 8. Design step 4 — Service interactions and dependencies

Each diagram shows one topic. Follow an arrow to see what one service sends to another. The dark green box highlights the main service. Rounded yellow boxes represent people or groups. The service codes match section 7.

### 8.1 Signing in and sharing posts

S03 records who belongs to each group. S04 uses that information when someone chooses an audience. S05 shows the post only to eligible readers.

![Signing in and sharing posts](Interactions-sharing.png)

Asha shares a photo with two groups. A third group cannot see it. A Community Account always publishes publicly, even when only a few people follow it.

Related requirements — R01–R05, R15–R16

### 8.2 Plant suggestions, health and reminders

S07 combines location with examples of what nearby gardeners grow. S09 keeps the journal and photos. S12 delivers the reminders scheduled in My Garden.

![Plant suggestions, health and reminders](Interactions-plants.png)

Proposed privacy rule — Use only local growing examples that gardeners agree to share. Plant Doctor can check a photo without opening the gardener’s journal.

Related requirements — R06–R11

### 8.3 Local produce and business ads

S10 handles both kinds of advertisement. For homegrown produce it checks group membership. For shops and nurseries it uses the business profile and the viewer’s location.

![Local produce and business ads](Interactions-ads.png)

A tomato ad stays in the seller’s selected local groups. A nearby nursery can advertise seedlings to people in the area. These are advertisements only.

Related requirements — R12, R17–R20

### 8.4 Community invitations and public events

S11 provides invitation templates and keeps the event details. An individual selects a community audience. An organisation uses its Community Account to announce public events and competitions.

![Community invitations and public events](Interactions-events.png)

A group member can forward a public poster to a group. This keeps the original announcement public. An invitation to a private garden showcase stays within its community.

Related requirements — R05, R13–R14, R21–R23

## 9. Design step 5 — UML use case diagrams

Each stick figure represents a role. Each oval describes an action in Garden Tile. A line connects a role to an action it can perform. One person can play several roles. A dashed «include» arrow points to an action that must happen every time. For example, finding nearby nursery ads always includes filtering ads by area.

### 9.1 Signing in and sharing posts

![Groups and posts](Use-Cases-sharing.png)

A member can share a post with one group, several groups or everyone. An organisation’s Community Account always publishes publicly.

Related requirements — R01–R05, R15–R16

### 9.2 Plant suggestions, health and reminders

![Plant care](Use-Cases-plants.png)

The same person can play both roles. A gardener can check a sick plant without first adding it to My Garden.

Related requirements — R06–R11

### 9.3 Local produce and business ads

![Marketplace ads](Use-Cases-ads.png)

A member can advertise produce only in local groups they belong to. Business ads reach nearby shoppers. A shop lists supplies and a nursery lists plants.

Related requirements — R12, R17–R20

### 9.4 Community invitations and public events

![Invitations and events](Use-Cases-events.png)

A local host invites community members. An event organiser uses a Community Account for public announcements. Forwarding a poster does not change its original audience.

Related requirements — R05, R13–R14, R21–R23
