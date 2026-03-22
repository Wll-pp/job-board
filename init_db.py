from app import app, db, Job

with app.app_context():
    db.drop_all()
    db.create_all()
    
    jobs_data = [
        Job(title='Python开发工程师', company='星火科技', city='北京', salary='15-25K'),
        Job(title='Java开发工程师', company='智云科技', city='上海', salary='18-28K'),
        Job(title='前端开发', company='数海信息', city='深圳', salary='12-20K'),
        Job(title='AI算法工程师', company='深蓝智能', city='杭州', salary='20-35K'),
        Job(title='后端开发(Python)', company='启明科技', city='广州', salary='14-24K'),
        Job(title='全栈开发', company='云创未来', city='北京', salary='16-26K'),
        Job(title='数据分析师', company='慧科数据', city='上海', salary='12-18K'),
        Job(title='Java后端', company='智联未来', city='深圳', salary='15-25K'),
        Job(title='测试开发', company='易测科技', city='杭州', salary='10-16K'),
        Job(title='运维工程师', company='云维科技', city='广州', salary='11-18K'),
    ]
    
    for job in jobs_data:
        db.session.add(job)
    
    db.session.commit()
    print("数据初始化完成！")