from config.stages import stages, get_stage


class Endpoints:

    STAGE = get_stage()

    create_user = f"{STAGE}/v2/pet"

