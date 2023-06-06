# FortiManager ADOM Change & Rollback SOP

1. Always enable **Workspace Mode (ADOM Lock)** before editing any Policy Package.
2. Run **Install Preview** and verify every CLI diff line before pushing to production HA clusters.
3. If a post-install anomaly occurs, revert immediately via **Device Manager -> Revision History -> Revert & Install**.
