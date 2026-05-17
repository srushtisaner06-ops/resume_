@app.route('/spell-check', methods=['POST'])
def spell_check():
    data = request.json
    text = data.get('text')
    
    prompt = f"""
    Check the following text for spelling and grammar errors and return the corrected version:
    
    {text}
    
    Return only the corrected text without explanations.
    """
    
    try:
        response = model.generate_content(prompt)
        corrected = response.text
        return jsonify({'success': True, 'corrected': corrected})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})
    



    @app.route('/preview-resume')
def preview_resume():
    resume_data = session.get('resume_data', {})
    template_id = session.get('template_id', 'template1')
    return render_template('preview_resume.html', resume_data=resume_data, template_id=template_id)
