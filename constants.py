# 账号常量


# 与账号绑定的流程常量

MANAGER_CODE = ''  # 本级经理编号

JUNIOR_CODE = ''

JUNIOR_MANAGER_CODE = ''

SAME_LEVEL_CODE = ''

SAME_LEVEL_MANAGER_CODE = ''

RESPONSIBLE_UNIT = ''  # 责任单位

RESPONSIBLE_CODE = ''  # 责任人员/措施落实负责人 编号

RESPONSIBLE_PERSON = ''  # 责任人员名称

VERIFICATION_UNIT = ''  # 验证单位

VERIFIER_CODE = ''  # 验证人员编号

VERIFICATION_PERSON = ''  # 验证人员名称

RECTIFICATION_UNIT = ''    #



# 账号流程常量绑定集合
ACCOUNT_FLOW_CONSTANTS = {

    # 风险专员
    'login_zy_z': {
        'MANAGER_CODE': 'login_jl_z',
        'RESPONSIBLE_CODE': 'login_zy_z',
        'VERIFIER_CODE': 'login_zy_z',
        'VERIFICATION_UNIT': '国航',
        'RESPONSIBLE_UNIT': '国航',
        'RESPONSIBLE_PERSON': '国航风险专员',
        'VERIFICATION_PERSON': '国航风险专员',
    },

    # 自动化责任专员-国航飞行总队
    'login_auto_zrzy_2':{

        'MANAGER_CODE': 'login_auto_zrjl_2',
        'RESPONSIBLE_CODE': 'login_auto_zrzy_2',
        'RECTIFICATION_UNIT': '国航飞行总队',

    },


    'login_auto_fxzy_2': {
            'MANAGER_CODE': 'login_jl_z',
            'JUNIOR_CODE': 'login_jl_z',
            'JUNIOR_MANAGER_CODE': 'login_jl_z',
            'SAME_LEVEL_CODE': 'login_jl_z',
            'SAME_LEVEL_MANAGER_CODE': 'login_jl_z',

            'RESPONSIBLE_CODE': 'login_zy_z',
            'VERIFIER_CODE': 'login_zy_z',
            'VERIFICATION_UNIT': '国航',
            'RESPONSIBLE_UNIT': '国航',
            'RESPONSIBLE_PERSON': '国航风险专员',
            'VERIFICATION_PERSON': '国航风险专员',
        },

}


def get_flow_constants(USERCODE):

    # 修改全局变量
    global MANAGER_CODE, RESPONSIBLE_CODE, VERIFIER_CODE, RESPONSIBLE_PERSON, VERIFICATION_PERSON, RESPONSIBLE_UNIT, VERIFICATION_UNIT

    constants_data = ACCOUNT_FLOW_CONSTANTS.get(USERCODE, {})

    MANAGER_CODE = constants_data.get('MANAGER_CODE', '')
    RESPONSIBLE_CODE = constants_data.get('RESPONSIBLE_CODE', '')
    VERIFIER_CODE = constants_data.get('VERIFIER_CODE', '')
    RESPONSIBLE_PERSON = constants_data.get('RESPONSIBLE_PERSON', '')
    VERIFICATION_PERSON = constants_data.get('VERIFICATION_PERSON', '')
    RESPONSIBLE_UNIT = constants_data.get('RESPONSIBLE_UNIT', '')
    VERIFICATION_UNIT = constants_data.get('VERIFICATION_UNIT', '')
