# Finished at Home — Complete Project Task Checklist

This checklist defines every task required to complete the project described by `README.md`.
Each checkbox is one atomic task. The core feature set is covered by Sections A through M and its acceptance verification is covered by Sections N through R. Sections S and T contain stabilization and deployment work, Section U is optional enhancements, and Section V is the final acceptance gate.

## Completion definitions

- `[x]` — Completed.
- `[~]` — Started but not yet completed.
- `[ ]` — Not started or not implemented.

- **Core complete:** A user can register, join or create a household, report supplies, share a single reliable shopping list, record a purchase, and view history on Android.
- **Project complete:** The core application passes testing, security, documentation, build, and deployment checks.
- **Optional enhancement complete:** The project also contains offline support, real-time updates, forecasts, budget estimates, and sharing integrations.

## Project statistics

| Status | Count | Percentage |
| --- | ---: | ---: |
| Completed (`[x]`) | 51 | 13.4% |
| Started, not completed (`[~]`) | 19 | 5.0% |
| Remaining (`[ ]`) | 311 | 81.6% |
| **Total atomic tasks** | **381** | **100%** |

- **Overall progress:** 70 tasks are complete or in progress (18.4%).
- **Core implementation:** Partial household and authentication foundations exist; the major remaining work is testing, frontend integration, persistence hardening, security verification, documentation, and release work.
- **Recalculation rule:** When task markers change, update these counts manually or replace this section with a script-generated summary.

## A. Repository and development setup

- [x] Ensure `.gitignore` excludes local virtual environments, build outputs, `.env` files, secrets, editor files, and cache directories.
- [x] Add a backend `.env.example` file containing placeholder MongoDB, JWT, and application settings.
- [ ] Add a frontend `.env.example` file containing a placeholder `EXPO_PUBLIC_API_URL` value.
- [ ] Remove the hard-coded JWT secret from backend configuration and load it exclusively from environment configuration.
- [x] Replace the placeholder root `main.py` entry point with the project's agreed root-level command or remove it if it is unused.
- [~] Verify Python 3.14 compatibility across the backend and test suite.
- [~] Add a backend dependency lock or requirements file that matches the dependencies in `pyproject.toml`.
- [ ] Add Ruff configuration for backend formatting and linting.
- [ ] Add ESLint and Prettier configuration for frontend TypeScript and React Native code.
- [ ] Create a conventional `main` branch and protected `dev` branch.
- [ ] Configure GitHub branch protection for pull-request review, passing status checks, conversation resolution, and no force-pushes.
- [ ] Add CI configuration that runs backend tests and frontend lint/type checks.

## B. MongoDB configuration and database data model

- [ ] Configure a development MongoDB Atlas cluster or local replica-set database.
- [ ] Separate development, test, and production MongoDB databases.
- [x] Move all MongoDB credentials out of source code and into environment variables.
- [~] Create the `users` collection data model with `_id`, `name`, `email`, `password_hash`, `created_at`, and `updated_at` fields.
- [~] Create the `households` collection data model with `_id`, `name`, `created_by`, `invite_code_hash`, `created_at`, and `updated_at` fields.
- [~] Create the `memberships` collection data model with `_id`, `user_id`, `household_id`, `role`, `status`, and `joined_at` fields.
- [ ] Create the `items` collection data model with `_id`, `household_id`, `name`, `normalized_name`, `is_permanent`, `usual_price_fcfa`, `active`, and `created_at` fields.
- [ ] Create the `requests` collection data model with `_id`, `household_id`, `item_id`, `status`, `reports`, `created_at`, `updated_at`, `resolved_at`, `active`, and `shopping_cycle_id` fields.
- [ ] Create the `purchases` collection data model with `_id`, `household_id`, `item_id`, `request_id`, `quantity`, `price_fcfa`, `bought_at`, and `recorded_by` fields.
- [ ] Create the `shopping_cycles` collection data model with `_id`, `household_id`, `started_at`, `closed_at`, and `status` fields.
- [~] Store every important date as a timezone-aware UTC datetime.
- [ ] Store every FCFA price and quantity as an integer or integer-compatible numeric value.
- [ ] Enforce a unique normalized email on the `users` collection.
- [ ] Enforce a unique hash on the `households` invitation-code field.
- [x] Enforce a unique combination of `user_id` and `household_id` in the memberships collection.
- [ ] Enforce a unique combination of `household_id` and `normalized_name` in the items collection.
- [ ] Enforce one active shopping request per household item and shopping cycle.
- [ ] Add the household-and-item lookup index for shopping requests.
- [ ] Add the household-and-purchase-date descending index for purchase history.
- [ ] Add a unique index on a purchase's `request_id`.
- [~] Add startup index initialization for every required collection.
- [ ] Verify duplicate-active-request prevention with concurrent database operations.
- [ ] Verify that MongoDB transactions run successfully against the configured replica set or Atlas deployment.

## C. Shared backend schemas and configuration

- [ ] Add a Pydantic registration request schema for name, normalized email, and password.
- [ ] Add a Pydantic login request schema compatible with the authentication flow.
- [ ] Add a Pydantic refresh-token request schema.
- [x] Add Pydantic schemas for household create and join operations.
- [ ] Add Pydantic schemas for member role updates.
- [ ] Add Pydantic schemas for item creation and item updates.
- [ ] Add Pydantic schemas for finished and almost-finished reports.
- [ ] Add Pydantic schemas for purchase quantity and FCFA price.
- [ ] Add a Pydantic response schema for users that excludes password hashes.
- [~] Add Pydantic response schemas for households, memberships, items, reports, shopping-list entries, and purchases.
- [~] Configure backend environment names and values for development and test runs.
- [ ] Configure CORS with an explicit allowlist for development and production origins.
- [x] Configure structured application startup and shutdown behavior.
- [ ] Remove the hard-coded development fallback secret before production use.
- [ ] Configure separate access-token and refresh-token lifetimes through environment variables.

## D. Authentication backend

- [x] Implement secure Argon2id password hashing during registration.
- [ ] Reject registration with an existing normalized email.
- [ ] Validate registration email and password input lengths.
- [ ] Implement login with email and password credentials.
- [ ] Return generic credentials errors that do not reveal whether an email exists.
- [ ] Create short-lived signed access tokens containing the user ID and token kind.
- [ ] Create longer-lived signed refresh tokens containing the user ID and token kind.
- [x] Implement `POST /api/v1/auth/register`.
- [x] Implement `POST /api/v1/auth/login`.
- [~] Implement `GET /api/v1/auth/me`.
- [x] Implement `POST /api/v1/auth/refresh`.
- [ ] Implement refresh-token invalidation or rotation so discarded refresh tokens cannot be reused.
- [ ] Implement `POST /api/v1/auth/logout`.
- [ ] Implement account deletion while preserving family-visible purchase and report history.
- [ ] Replace deleted user identifiers or names with anonymized membership history values.
- [ ] Prevent deleted users from authenticating or refreshing a session.
- [x] Return consistent JSON error bodies containing a machine-readable code and message.
- [ ] Prevent authentication tokens and passwords from appearing in application logs.

## E. Household backend

- [x] Implement `POST /api/v1/households` to create a household.
- [~] Assign the household creator the `parent` role automatically.
- [x] Generate a difficult-to-guarantee-but-randomly-generated invitation code for every household.
- [~] Store only a hash of each invitation code in MongoDB.
- [ ] Implement `GET /api/v1/households` for the authenticated user's households.
- [ ] Implement `GET /api/v1/households/{household_id}` for household details.
- [ ] Reject household detail access for non-members.
- [~] Implement `POST /api/v1/households/join` for invitation-code joining.
- [x] Assign joining users the `child` role by default.
- [x] Prevent the same user from joining the same household twice.
- [x] Implement invitation-code rotation for Parents.
- [x] Implement `GET /api/v1/households/{household_id}/members` for members.
- [ ] Implement `PATCH /api/v1/households/{household_id}/members/{member_id}` for Parent role changes.
- [ ] Prevent a Parent from changing the role of another member when that member is the final remaining Parent.
- [ ] Prevent a member from removing or demoting themselves in a way that would leave no Parent.
- [ ] Implement membership removal or leave-household behavior for the README's membership-management requirement.
- [ ] Implement invitation-attempt rate limiting by authenticated user and time window.
- [ ] Add a revocation or deactivation mechanism for old invitation codes.
- [~] Ensure every household endpoint verifies household membership.

## F. Household item backend

- [x] Implement `POST /api/v1/households/{household_id}/items` for Parent item creation.
- [x] Implement `GET /api/v1/households/{household_id}/items` for member item retrieval.
- [ ] Implement `PATCH /api/v1/items/{item_id}` for Parent item updates.
- [ ] Implement item deactivation or deletion through `DELETE /api/v1/items/{item_id}` for Parents.
- [x] Normalize item names by trimming repeated whitespace and applying case-insensitive matching.
- [x] Reject duplicate item names within the same household.
- [x] Enforce non-negative integer validation for usual item prices.
- [x] Prevent Children from creating items.
- [~] Prevent Children from editing items.
- [~] Prevent Children from deleting or deactivating items.
- [~] Prevent Parents and Children from accessing items owned by another household.
- [ ] Preserve purchase history when an item is deleted or deactivated.
- [ ] Implement permanent-item toggling for Parents.

## G. Shopping request backend

- [x] Implement `POST /api/v1/requests` for reporting a household item.
- [x] Authenticate every shopping-request operation.
- [x] Verify that the reporter belongs to the reported item's household.
- [x] Verify that the item belongs to the submitted household.
- [x] Accept only `almost_finished` or `finished` report statuses.
- [x] Add every individual report to report history with reporter, status, and timestamp.
- [x] Merge reports for the same household item into one active shopping-list entry.
- [x] Upgrade an active `almost_finished` entry to `finished` when a finished report arrives.
- [x] Do not downgrade an existing `finished` entry to `almost_finished`.
- [x] Implement an idempotency key header or request field for repeated taps and retry requests.
- [x] Return the existing active entry unchanged when an idempotent retry is received.
- [~] Implement atomic duplicate-request protection in MongoDB.
- [x] Implement `GET /api/v1/households/{household_id}/list`.
- [x] Return all active shopping needs only once per household item.
- [ ] Return current status, reporter names, and report timestamps in shopping-list entries.
- [ ] Retain unpurchased shopping-list entries after a shopping trip is completed.
- [ ] Implement `GET /api/v1/requests/{request_id}` for request details.
- [ ] Verify that request-detail access is limited to members of the request's household.
- [ ] Implement permitted `PATCH /api/v1/requests/{request_id}` status updates.
- [ ] Prevent Children from changing bought status directly.
- [ ] Implement shopping-cycle creation for a household.
- [ ] Associate every active request with the household's current shopping cycle.
- [ ] Close the completed shopping cycle before starting the next cycle.
- [ ] Add unpurchased items to the next active cycle without creating duplicates.
- [ ] Automatically add permanent items to each new shopping cycle.
- [ ] Implement permanent-item creation behavior without duplicate active entries.

## H. Purchase backend

- [x] Implement `POST /api/v1/requests/{request_id}/purchase` for Parents.
- [x] Reject purchase attempts by Children in the backend.
- [x] Validate that the purchase price is a non-negative integer.
- [x] Validate that quantity is greater than zero.
- [x] Verify that the request is active before recording a purchase.
- [x] Create a purchase record containing item, household, quantity, price, buyer, and timestamp.
- [x] Mark the purchased request as inactive and resolved in the same atomic transaction.
- [ ] Update the item's usual price from the purchase price divided by quantity.
- [x] Preserve request and purchase history after the request is resolved.
- [x] Reject duplicate purchase attempts for the same request ID.
- [ ] Return the created purchase record in the success response.
- [x] Implement `GET /api/v1/households/{household_id}/purchases` with pagination.
- [x] Limit purchase-history access to household members.
- [~] Return purchase item names, quantities, FCFA prices, dates, and recording users.
- [x] Implement `GET /api/v1/households/{household_id}/report` for household spending.
- [x] Aggregate spending by item for each household.
- [x] Aggregate purchase frequency and total spent for each household item.
- [ ] Keep report access read-only for Children.
- [ ] Record purchase history even if an item is later edited or deactivated.

## I. Frontend project foundation

- [ ] Replace the starter screen with the application's actual navigation structure.
- [ ] Install and configure Axios for backend HTTP communication.
- [ ] Install Expo Secure Store for authentication credentials.
- [ ] Install NetInfo for connectivity state detection.
- [ ] Install AsyncStorage only for non-sensitive cached data.
- [ ] Create a central API client with the base URL and JSON headers.
- [ ] Create a request interceptor that attaches the current access token.
- [ ] Create a response interceptor that refreshes an expired access token once.
- [ ] Redirect the user to login when refresh authentication fails.
- [ ] Store access and refresh credentials in Expo Secure Store rather than AsyncStorage.
- [ ] Create shared TypeScript types for users, households, members, items, reports, requests, purchases, and API errors.
- [ ] Create reusable loading, empty-state, error, and confirmation components.
- [ ] Create reusable form input, primary button, item card, and member card components.
- [ ] Create theme constants for colors, spacing, typography, and currency display.
- [ ] Configure environment-based API URLs for emulator, physical device, and production builds.
- [ ] Configure the backend host to listen on `0.0.0.0` in local physical-device testing.
- [ ] Configure Expo application name, icon, splash screen, Android package identifier, and app version.

## J. Frontend authentication and account screens

- [ ] Create a registration screen.
- [ ] Validate registration name, email, password, and password confirmation before submission.
- [ ] Display backend registration errors as user-readable messages.
- [ ] Create a login screen.
- [ ] Validate login email and password before submission.
- [ ] Store the returned tokens securely after login or registration.
- [ ] Restore an authenticated session at application startup.
- [ ] Create a logout action that calls the backend and clears local credentials.
- [ ] Create a profile or account screen showing the current user.
- [ ] Add account-deletion confirmation and submission behavior.
- [ ] Add loading states to authentication requests.
- [ ] Route unauthenticated users away from protected screens.
- [ ] Route authenticated users into their household experience.

## K. Frontend household and member screens

- [ ] Create a household dashboard listing all households the user belongs to.
- [ ] Create a household creation screen.
- [ ] Create a household join screen for invitation codes.
- [ ] Create a household switcher if the user belongs to multiple households.
- [ ] Create a household details screen.
- [ ] Create a household members screen.
- [ ] Distinguish Parent and Child UI permissions visually and behaviorally.
- [ ] Create an invitation-code display screen for Parents.
- [ ] Create an invitation-code rotation action for Parents.
- [ ] Create a member-role management action for Parents.
- [ ] Prevent a Child from seeing or invoking management actions.
- [ ] Create a leave-household action.
- [ ] Display clear confirmation and success states for household actions.

## L. Frontend item and shopping-list screens

- [ ] Create a household item catalogue screen.
- [ ] Create a Parent-only item creation form.
- [ ] Create a Parent-only item editing form.
- [ ] Create a Parent-only item deletion or deactivation action.
- [ ] Create a permanent-item toggle in the item management flow.
- [ ] Create a finished or almost-finished reporting action for each item.
- [ ] Prevent duplicate visible shopping-list entries after merged reports.
- [ ] Create the shared shopping-list screen.
- [ ] Display each item's current status.
- [ ] Display each item's reporter names and report timestamps.
- [ ] Display the estimated shopping total.
- [ ] Display how many list items have no usable price.
- [ ] Add pull-to-refresh behavior to household and shopping-list screens.
- [ ] Add loading placeholders during shopping-list requests.
- [ ] Add retry behavior after network failures.
- [ ] Preserve unpurchased items in the next visible shopping cycle.

## M. Frontend shopping and purchase history

- [ ] Create a Parent-only shopping mode screen.
- [ ] Render all active shopping items in shopping mode.
- [ ] Create an item selection or purchase action for Parents.
- [ ] Create a purchase confirmation form with price and quantity fields.
- [ ] Validate that quantity is greater than zero.
- [ ] Validate that FCFA price is non-negative and integer-based.
- [ ] Display a confirmation before submitting a purchase.
- [ ] Remove successfully purchased items from the active shopping list.
- [ ] Show an error and leave the item active if purchase submission fails.
- [ ] Make repeated purchase submissions idempotent for the user.
- [ ] Create a purchase-history screen.
- [ ] Display purchase item name, quantity, price, date, and recorder.
- [ ] Paginate or incrementally load purchase history.
- [ ] Allow read-only purchase-history access for Children.
- [ ] Create a household spending report screen.
- [ ] Display spending totals and item purchase frequency.
- [ ] Render prices consistently in FCFA formatting.

## N. UX, accessibility, and resilience

- [ ] Add network-error handling to every backend-dependent frontend flow.
- [ ] Add loading indicators to every asynchronous submission.
- [ ] Add empty-state screens for no households, no items, no shopping needs, and no purchases.
- [ ] Add input validation to every form.
- [ ] Ensure touch targets are usable on small Android screens.
- [ ] Test the application at representative small, medium, and large Android screen sizes.
- [ ] Add accessible labels to icon buttons and form controls.
- [ ] Verify readable color contrast for text and status badges.
- [ ] Add retry and refresh actions when backend requests fail.
- [ ] Ensure expired access tokens are refreshed or replaced without corrupting visible state.
- [ ] Ensure screen navigation always reflects the current authentication state.
- [ ] Ensure permission-dependent UI is backed by backend authorization, not UI hiding alone.

## O. Backend tests

- [ ] Add pytest configuration for the test MongoDB database.
- [ ] Test successful and duplicate user registration.
- [ ] Test login with valid credentials.
- [ ] Test login with invalid credentials.
- [ ] Test access-token creation and access-token validation.
- [ ] Test refresh-token creation and refresh-token validation.
- [ ] Test logout and refresh-token invalidation behavior.
- [ ] Test household creation and creator Parent assignment.
- [ ] Test joining a household with a valid invitation code.
- [ ] Test joining a household with an invalid invitation code.
- [ ] Test invitation-attempt rate limiting.
- [ ] Test duplicate membership prevention.
- [ ] Test that household details are inaccessible to non-members.
- [ ] Test Parent item creation.
- [ ] Test Child rejection from item creation.
- [ ] Test item normalized-name duplicate prevention.
- [ ] Test Parent item editing and deletion.
- [ ] Test Child rejection from item editing and deletion.
- [ ] Test reporting finished and almost-finished statuses.
- [ ] Test merged report entries for duplicate reports.
- [ ] Test preserved individual report history.
- [ ] Test idempotent repeated report submissions.
- [ ] Test status escalation from almost-finished to finished.
- [ ] Test purchase recording by a Parent.
- [ ] Test purchase rejection by a Child.
- [ ] Test invalid purchase prices and quantities.
- [ ] Test duplicate purchase prevention.
- [ ] Test atomic request resolution and purchase creation.
- [ ] Test permanent-item insertion into a new cycle.
- [ ] Test purchase-history filtering and pagination.
- [ ] Test household spending aggregation.
- [ ] Test account deletion and anonymized history preservation.
- [ ] Ensure no test uses live credentials or a production database.

## P. API and database verification

- [ ] Verify every documented endpoint appears in FastAPI OpenAPI documentation.
- [ ] Verify all protected endpoints require an access token.
- [ ] Verify every household endpoint checks membership.
- [ ] Verify every Parent endpoint rejects Child members server-side.
- [ ] Verify request endpoints reject cross-household item and household combinations.
- [ ] Verify all unique MongoDB indexes exist after startup.
- [ ] Verify duplicate memberships cannot be created.
- [ ] Verify duplicate item names cannot be created within one household.
- [ ] Verify duplicate active requests cannot be created concurrently.
- [ ] Verify purchase records remain after request resolution.
- [ ] Verify report history remains after duplicate reports are merged.
- [ ] Verify users cannot read another household's data by ID guessing.
- [ ] Run an end-to-end API sequence using Postman or Hoppscotch.
- [ ] Save or document the final API collection for the team.

## Q. End-to-end application verification

- [ ] Register a Parent account.
- [ ] Log in and obtain an access token.
- [ ] Create a household and confirm automatic Parent assignment.
- [ ] Copy and share the invitation code.
- [ ] Register a Child account.
- [ ] Join the household using the invitation code.
- [ ] Confirm that both accounts see the household members.
- [ ] Add rice and other household items as the Parent.
- [ ] Confirm that the Child can view the item catalogue.
- [ ] Confirm that the Child cannot add or edit items.
- [ ] Report rice as finished from the Child account.
- [ ] Confirm that rice appears once on the shared list.
- [ ] Report the same rice item from the Parent account.
- [ ] Confirm that the report history contains both timestamps and reporters.
- [ ] Confirm that the Parent sees rice in shopping mode.
- [ ] Confirm that the Child cannot record a purchase directly.
- [ ] Record rice as bought with quantity and FCFA price.
- [ ] Confirm that rice leaves the active shopping list.
- [ ] Confirm that the purchase appears in purchase history for both roles.
- [ ] Retain all unpurchased items for the next shopping trip.
- [ ] Complete one shopping cycle and confirm permanent items recur correctly.
- [ ] Test the complete workflow on Android or Expo Go.

## R. Security and privacy

- [ ] Hash passwords with Argon2id and never store plaintext passwords.
- [ ] Store invitation codes as hashes and never as plaintext in MongoDB.
- [ ] Use short-lived access tokens and a controlled refresh strategy.
- [ ] Store mobile tokens in Expo Secure Store.
- [ ] Enforce MongoDB privacy by routing every database operation through FastAPI.
- [ ] Validate all input sizes and numeric ranges on the backend.
- [ ] Configure trusted CORS origins in production.
- [ ] Use HTTPS for deployed backend and API traffic.
- [ ] Never include database credentials, JWT secrets, or private keys in frontend environment variables.
- [ ] Verify `.env` files are excluded from Git history and GitHub pushes.
- [ ] Remove or rotate any secret that was committed before the security cleanup.
- [ ] Avoid logging passwords, authorization headers, refresh tokens, or database credentials.
- [ ] Restrict production MongoDB network access and database-user permissions.
- [ ] Define and document account-deletion and household-membership removal behavior.
- [ ] Run a dependency vulnerability check for Python and npm packages.

## S. Testing, stabilization, and documentation

- [ ] Run the complete pytest suite and confirm a passing result.
- [ ] Run backend formatting and lint checks and resolve every violation.
- [ ] Run frontend type checking and resolve every error.
- [ ] Run frontend lint checks and resolve every violation.
- [ ] Test invalid form inputs on every frontend form.
- [ ] Test network-disconnection behavior in the mobile application.
- [ ] Test expired access-token behavior.
- [ ] Test empty, loading, success, and error states for every main screen.
- [ ] Test the application on at least one real Android device.
- [ ] Test the application on a physical device using the computer's LAN IP rather than `localhost`.
- [ ] Fix each P0 core-workflow failure before release.
- [ ] Add setup troubleshooting for MongoDB, Expo, and frontend-backend connectivity.
- [ ] Update `README.md` so setup commands match the actual project structure and package manager.
- [ ] Document all final environment variable names and example values.
- [ ] Document all implemented API endpoints and required permissions.
- [ ] Document the final MongoDB collections, field names, and indexes.
- [ ] Document the Android build and distribution process.
- [ ] Add a concise project status section showing implemented, partial, and pending features.

## T. Deployment and release

- [ ] Create separate development, test, and production backend configuration values.
- [ ] Create a production MongoDB Atlas database separate from development data.
- [ ] Configure production database-user permissions with least privilege.
- [ ] Restrict MongoDB network access to approved deployment locations.
- [ ] Choose a backend hosting provider and configure deployment from GitHub.
- [ ] Configure the production MongoDB URI as a hosting secret.
- [ ] Configure the production JWT secret as a hosting secret.
- [ ] Configure HTTPS on the deployed backend domain.
- [ ] Configure the production API URL in the Expo environment.
- [ ] Build a release APK or Android App Bundle.
- [ ] Set the application name, icon, splash screen, package identifier, and version code.
- [ ] Test the release build against the deployed backend.
- [ ] Configure database backups and monitoring.
- [ ] Configure backend error logging without sensitive credential data.
- [ ] Choose an Android distribution channel and follow its current publishing requirements.
- [ ] Prepare release testing for the Google Play or alternative distribution process.

## U. Optional enhancement backlog

These tasks are enhancements and should not block the initial core shopping workflow unless the project team explicitly declares them required.

- [ ] Implement offline shopping-list caching with AsyncStorage.
- [ ] Detect network availability and display an offline status.
- [ ] Queue item reports while offline.
- [ ] Synchronize queued reports when connectivity returns.
- [ ] Prevent duplicate queued reports during synchronization.
- [ ] Implement real-time shopping-list updates between household members.
- [ ] Collect enough purchase history to estimate supply finish dates.
- [ ] Implement item-level purchase-gap forecasting.
- [ ] Display estimated next-needed dates only when enough history exists.
- [ ] Aggregate monthly purchase totals.
- [ ] Add a household monthly shopping-budget estimate.
- [ ] Add WhatsApp shopping-list sharing.
- [ ] Add SMS shopping-list sharing.
- [ ] Format shared shopping lists for readable mobile messaging.

## V. Final acceptance gate

- [ ] Verify that a Parent can complete account registration and household setup.
- [ ] Verify that a Child can join and use the same household.
- [ ] Verify that the shared shopping list never exposes duplicate active entries for one item.
- [ ] Verify that report history and timestamps remain visible.
- [ ] Verify that only Parents can manage items, membership, invitation codes, and purchases server-side.
- [ ] Verify that Children can report items and view history only.
- [ ] Verify that purchase prices and quantities are stored as valid integers in FCFA.
- [ ] Verify that completed purchases persist and cannot be deleted accidentally.
- [ ] Verify that permanent items appear in every shopping cycle without duplicates.
- [ ] Verify that unpurchased items remain available for later shopping trips.
- [ ] Verify that the frontend communicates only through the backend API.
- [ ] Verify that MongoDB credentials are absent from frontend code and logs.
- [ ] Verify that all core pytest tests pass.
- [ ] Verify that the mobile application passes the complete Parent-and-Child workflow test.
- [ ] Verify that a release build can reach the deployed backend over HTTPS.
- [ ] Verify that all core acceptance tasks are checked and reviewed before declaring the project complete.
