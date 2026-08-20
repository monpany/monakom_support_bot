from data.guides import GUIDES


class GuideRepository:
    def get_all(self):
        return GUIDES

    def get_by_id(self, guide_id: str):
        for guide in GUIDES:
            if guide.id == guide_id:
                return guide
        return None
