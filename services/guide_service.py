from repositories.guide_repository import GuideRepository


class GuideService:
    def __init__(self, repository: GuideRepository) -> None:
        self.repository = repository

    def get_all_guides(self):
        return self.repository.get_all()

    def get_guide_by_id(self, guide_id: str):
        return self.repository.get_by_id(guide_id)
