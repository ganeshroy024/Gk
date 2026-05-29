#!/usr/bin/env python3
"""
Fix duplicate questions in gk-2000-questions.html.
- Finds all qblock divs
- Detects duplicates by question+answer text
- Replaces duplicates with new unique questions
- Re-numbers all questions sequentially 1 to 2000
"""

import re
import sys

HTML_FILE = '/projects/sandbox/Gk/gk-2000-questions.html'

replacements = [
    ('তক্ষশিলা বিশ্ববিদ্যালয় কোথায় ছিল?', 'বর্তমান পাকিস্তানে (রাওয়ালপিন্ডির কাছে)', 'তক্ষশিলা প্রাচীন বিশ্বের অন্যতম শিক্ষাকেন্দ্র। চাণক্য এখানে শিক্ষকতা করতেন।'),
    ('বৈদিক যুগে প্রধান পেশা কী ছিল?', 'পশুপালন ও কৃষি', 'ঋগ্বৈদিক যুগে পশুপালন ও পরবর্তী বৈদিক যুগে কৃষি প্রধান পেশা ছিল।'),
    ('আজন্তা গুহাচিত্র কোন ধর্মের সাথে সম্পর্কিত?', 'বৌদ্ধধর্ম', 'মহারাষ্ট্রের আজন্তায় ২৯টি গুহা আছে। বুদ্ধের জীবন ও জাতক কাহিনী চিত্রিত।'),
    ('ইন্দিরা গান্ধী কত সালে হত্যার শিকার হন?', '১৯৮৪ সাল', '১৯৮৪ সালের ৩১ অক্টোবর তাঁর দুই শিখ দেহরক্ষী তাঁকে গুলি করে হত্যা করেন।'),
    ('ভারতে প্রথম পঞ্চবার্ষিকী পরিকল্পনা কবে শুরু হয়?', '১৯৫১ সাল', 'প্রথম পঞ্চবার্ষিকী পরিকল্পনা কৃষি ও সেচ উন্নয়নে জোর দেয়। হ্যারড-ডোমার মডেল অনুসরণ করে।'),
    ('ভারতের সবচেয়ে পুরনো পর্বত কোনটি?', 'আরাবল্লী', 'আরাবল্লী পর্বত প্রায় ৩৫০ কোটি বছর পুরনো। সর্বোচ্চ শৃঙ্গ গুরুশিখর।'),
    ('ভারতের বৃহত্তম মিঠা জলের হ্রদ কোনটি?', 'উলার হ্রদ (জম্মু ও কাশ্মীর)', 'উলার হ্রদ ঝিলম নদীর ওপর অবস্থিত। আয়তন প্রায় ১৬০ বর্গ কিমি।'),
    ('ভারত-পাক সীমান্তে ওয়াঘা বর্ডার কোন রাজ্যে?', 'পাঞ্জাব', 'ওয়াঘা বর্ডার অমৃতসর থেকে ৩২ কিমি দূরে। প্রতিদিন Beating Retreat হয়।'),
    ('ভারতের সর্বোচ্চ সামরিক পদ কোনটি?', 'ফিল্ড মার্শাল', 'স্যাম মানেকশ ও কে. এম. কারিয়াপ্পা এই পদ পেয়েছেন।'),
    ('বিশ্ব বাণিজ্য সংস্থা (WTO) কবে প্রতিষ্ঠিত হয়?', '১ জানুয়ারি ১৯৯৫', 'WTO GATT-এর স্থলে প্রতিষ্ঠিত। সদর দপ্তর জেনেভায়। ১৬৪টি সদস্য দেশ।'),
    ('সিন্ধু সভ্যতায় কোন শস্য চাষ হত?', 'গম ও যব', 'প্রধানত গম, যব, তুলা, তিল চাষ হত। ধান চাষের প্রমাণ শুধু লোথালে।'),
    ('ভারতের কোন রাজ্যে সবচেয়ে বেশি মশলা উৎপাদন হয়?', 'কেরালা', 'কেরালাকে মশলার বাগান বলা হয়। এলাচ, গোলমরিচ প্রচুর উৎপাদিত।'),
    ('জাতীয় সংহতি দিবস কবে?', '১৯ নভেম্বর', 'ইন্দিরা গান্ধীর জন্মদিনে পালিত হয়।'),
    ('প্রথম ভারতীয় মহাকাশচারী কে?', 'রাকেশ শর্মা', '১৯৮৪ সালে সোভিয়েত মহাকাশযানে মহাকাশে যান।'),
    ('ভারতের প্রথম কৃত্রিম উপগ্রহ কোনটি?', 'আর্যভট্ট (১৯৭৫)', '১৯৭৫ সালের ১৯ এপ্রিল সোভিয়েত রকেটের সাহায্যে উৎক্ষেপণ।'),
    ('পৃথিবীর সবচেয়ে বড় গণতন্ত্র কোনটি?', 'ভারত', 'জনসংখ্যার ভিত্তিতে বিশ্বের বৃহত্তম গণতন্ত্র।'),
    ('হিমোফিলিয়া কী?', 'রক্ত জমাট না বাঁধার রোগ', 'বংশগত রোগ। X-ক্রোমোজোম বাহিত। পুরুষদের বেশি হয়।'),
    ('ভিটামিন K-র কাজ কী?', 'রক্ত জমাট বাঁধতে সাহায্য করা', 'সবুজ শাকসবজি এর প্রধান উৎস।'),
    ('গ্লুকোমা কোন অঙ্গের রোগ?', 'চোখ', 'চোখের অভ্যন্তরীণ চাপ বেড়ে দৃষ্টিস্নায়ু ক্ষতিগ্রস্ত হয়।'),
    ('তড়িৎ প্রবাহের দিক কোন দিকে?', 'ধনাত্মক থেকে ঋণাত্মক প্রান্তে', 'প্রচলিত তড়িৎ প্রবাহ ধনাত্মক থেকে ঋণাত্মক প্রান্তে। ইলেকট্রন উল্টো দিকে চলে।'),
    ('হাবল টেলিস্কোপ কবে উৎক্ষেপণ হয়?', '১৯৯০ সাল', 'NASA পৃথিবীর কক্ষপথে স্থাপন করে মহাকাশ পর্যবেক্ষণের জন্য।'),
    ('সবচেয়ে হালকা ধাতু কোনটি?', 'লিথিয়াম', 'ঘনত্ব ০.৫৩৪ গ্রাম/সিসি। ব্যাটারিতে বহুল ব্যবহৃত।'),
    ('সবচেয়ে ভারী প্রাকৃতিক ধাতু কোনটি?', 'অসমিয়াম', 'ঘনত্ব ২২.৫৯ গ্রাম/সিসি। প্লাটিনাম গ্রুপের ধাতু।'),
    ('ড্রাই আইস কী?', 'কঠিন কার্বন ডাই অক্সাইড', '-৭৮.৫°C তাপমাত্রায় CO2 কঠিন হয়। সরাসরি গ্যাসে পরিণত হয় (ঊর্ধ্বপাতন)।'),
    ('পারমাণবিক সংখ্যা কী?', 'নিউক্লিয়াসে প্রোটনের সংখ্যা', 'এটি মৌলের পরিচয় নির্ধারণ করে। প্রতিটি মৌলের পারমাণবিক সংখ্যা আলাদা।'),
    ('ক্রিকেটে হ্যাটট্রিক কী?', 'পরপর তিন বলে তিন উইকেট', 'একজন বোলার পরপর তিনটি বলে তিনটি উইকেট নিলে হ্যাটট্রিক।'),
    ('T20 বিশ্বকাপ ২০০৭ ফাইনালে ভারত কাকে হারায়?', 'পাকিস্তান', 'ধোনির নেতৃত্বে জোহানেসবার্গে ভারত পাকিস্তানকে ৫ রানে হারায়।'),
    ('বিশ্বকাপ ক্রিকেটে সবচেয়ে বেশি রান কার?', 'শচীন তেন্ডুলকর (২,২৭৮)', '৬টি বিশ্বকাপে মোট ২,২৭৮ রান করেছেন।'),
    ('ফুটবলে হ্যাটট্রিক কী?', 'এক ম্যাচে তিন গোল', 'একজন খেলোয়াড় এক ম্যাচে তিনটি গোল করলে হ্যাটট্রিক।'),
    ('দাবা খেলার উৎপত্তি কোন দেশে?', 'ভারত', 'প্রাচীন নাম চতুরঙ্গ। গুপ্তযুগে জনপ্রিয় ছিল।'),
    ('বিশ্বনাথন আনন্দ কোন খেলায় বিখ্যাত?', 'দাবা', 'ভারতের প্রথম দাবা গ্র্যান্ডমাস্টার। একাধিকবার বিশ্ব চ্যাম্পিয়ন।'),
    ('কোন ভিটামিন জলে দ্রবণীয়?', 'ভিটামিন B ও C', 'A, D, E, K চর্বিতে দ্রবণীয়।'),
    ('থাইরয়েড গ্রন্থি কোথায় অবস্থিত?', 'গলায় (শ্বাসনালীর সামনে)', 'প্রজাপতি আকৃতির। থাইরক্সিন হরমোন ক্ষরণ করে।'),
    ('মানব দেহে সবচেয়ে লম্বা কোষ কোনটি?', 'নিউরন (স্নায়ু কোষ)', 'এক মিটার পর্যন্ত লম্বা হতে পারে।'),
    ('অগ্ন্যাশয় কোন দুটি কাজ করে?', 'পাচক রস ও ইনসুলিন ক্ষরণ', 'একইসাথে বহিঃক্ষরা ও অন্তঃক্ষরা গ্রন্থি হিসেবে কাজ করে।'),
    ('নোবেল পুরস্কারে কত টাকা দেওয়া হয়?', 'প্রায় ১১ মিলিয়ন সুইডিশ ক্রোনা', 'আলফ্রেড নোবেলের সম্পত্তির সুদ থেকে পুরস্কারের অর্থ আসে।'),
    ('সি.ভি.রমন পদার্থবিদ্যায় কিসের জন্য নোবেল পান?', 'রমন প্রভাব (আলোর বিচ্ছুরণ)', '১৯২৮ সালে আবিষ্কার করেন এবং ১৯৩০ সালে নোবেল পান।'),
    ('সত্যজিৎ রায় কোন পুরস্কার পেয়েছিলেন?', 'অস্কার (লাইফটাইম অ্যাচিভমেন্ট, ১৯৯২)', 'চলচ্চিত্রে আজীবন অবদানের জন্য সম্মানসূচক অস্কার পান।'),
    ('জাতীয় প্রযুক্তি দিবস কবে?', '১১ মে', '১৯৯৮ সালের পোখরান পারমাণবিক পরীক্ষার স্মরণে পালিত হয়।'),
    ('বিশ্ব মহাসাগর দিবস কবে?', '৮ জুন', 'সমুদ্র সম্পদ সংরক্ষণ ও দূষণ রোধে সচেতনতা তৈরির জন্য পালিত।'),
    ('ইন্টারনেটে IP কোন স্তরে কাজ করে?', 'নেটওয়ার্ক স্তরে (Layer 3)', 'OSI মডেলের তৃতীয় স্তরে ডেটা প্যাকেট রাউটিং হয়।'),
    ('SQL কী?', 'Structured Query Language', 'ডেটাবেস পরিচালনার ভাষা। ডেটা যোগ, খোঁজা, আপডেট করতে ব্যবহৃত।'),
    ('RAM ও ROM-এর মূল পার্থক্য কী?', 'RAM অস্থায়ী, ROM স্থায়ী', 'RAM-এর ডেটা বিদ্যুৎ বন্ধে মুছে যায়। ROM-এর থাকে।'),
    ('ভারতের প্রথম সুপারকম্পিউটার কোনটি?', 'পরম ৮০০০ (১৯৯১)', 'C-DAC পুণেতে বিজয় ভাটকরের নেতৃত্বে তৈরি।'),
    ('ISRO-র সদর দপ্তর কোথায়?', 'বেঙ্গালুরু', '১৯৬৯ সালে প্রতিষ্ঠিত। বিক্রম সারাভাই ভারতীয় মহাকাশ কর্মসূচির জনক।'),
    ('মঙ্গলযান (MOM) কবে মঙ্গলে পৌঁছায়?', '২৪ সেপ্টেম্বর ২০১৪', 'ভারত প্রথম প্রচেষ্টায় মঙ্গল কক্ষপথে পৌঁছানো প্রথম দেশ। খরচ মাত্র ₹৪৫০ কোটি।'),
]

def make_qblock(num, question, answer, explanation):
    """Create a qblock div string."""
    return (
        f'<div class="qblock">'
        f'<p class="q"><span class="qnum">{num}</span>{question}</p>'
        f'<p class="a"><span class="lbl">উত্তর:</span> <span class="ans">{answer}</span></p>'
        f'<p class="ex"><span class="lbl">ব্যাখ্যা:</span> {explanation}</p>'
        f'</div>'
    )

def extract_qa(block):
    """Extract question text and answer text from a qblock."""
    q_match = re.search(r'<span class="qnum">\d+</span>(.*?)</p>', block)
    a_match = re.search(r'<span class="ans">(.*?)</span>', block)
    question = q_match.group(1).strip() if q_match else ''
    answer = a_match.group(1).strip() if a_match else ''
    return (question, answer)

def main():
    with open(HTML_FILE, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find all qblock divs
    # Each qblock is on its own line: <div class="qblock">...</div>
    qblock_pattern = re.compile(r'<div class="qblock">.*?</div>')
    blocks = qblock_pattern.findall(content)
    
    print(f"Total qblocks found: {len(blocks)}")
    
    # Find duplicates
    seen = {}
    duplicates = []  # list of (index, block) for duplicate blocks
    unique_blocks = []
    
    for i, block in enumerate(blocks):
        qa = extract_qa(block)
        if qa in seen:
            duplicates.append((i, block))
            # Mark as duplicate - will be replaced
            unique_blocks.append(None)
        else:
            seen[qa] = i
            unique_blocks.append(block)
    
    print(f"Duplicates found: {len(duplicates)}")
    
    if len(duplicates) < 46:
        print(f"WARNING: Expected 46 duplicates but found {len(duplicates)}")
    
    # Replace duplicates with new questions
    replacement_idx = 0
    for i, block in enumerate(unique_blocks):
        if block is None:
            if replacement_idx < len(replacements):
                q, a, ex = replacements[replacement_idx]
                unique_blocks[i] = make_qblock(0, q, a, ex)  # number will be fixed later
                replacement_idx += 1
            else:
                # If more duplicates than replacements, remove extra
                unique_blocks[i] = '__REMOVE__'
    
    # Remove extras if any
    unique_blocks = [b for b in unique_blocks if b != '__REMOVE__']
    
    # Keep only first 2000 blocks
    if len(unique_blocks) > 2000:
        print(f"Trimming from {len(unique_blocks)} to 2000 blocks")
        unique_blocks = unique_blocks[:2000]
    
    print(f"Final block count: {len(unique_blocks)}")
    
    # Re-number all blocks sequentially
    renumbered_blocks = []
    for i, block in enumerate(unique_blocks):
        num = i + 1
        # Replace the qnum content
        new_block = re.sub(
            r'<span class="qnum">\d+</span>',
            f'<span class="qnum">{num}</span>',
            block
        )
        renumbered_blocks.append(new_block)
    
    # Now rebuild the HTML file
    # Split into: before first qblock, qblocks, after last qblock
    first_qblock_pos = content.find('<div class="qblock">')
    
    # Find the last qblock ending
    last_qblock_end = content.rfind('</div>\n</section>')
    # Actually, let's find the position after the last qblock div
    # The qblocks are within sections. Let's be more careful.
    
    # Strategy: replace all qblock lines in the content
    # Split content by lines
    lines = content.split('\n')
    
    new_lines = []
    qblock_line_indices = []
    
    for idx, line in enumerate(lines):
        if '<div class="qblock">' in line:
            qblock_line_indices.append(idx)
        
    print(f"Qblock lines found: {len(qblock_line_indices)}")
    
    # Replace qblock lines with renumbered blocks
    block_idx = 0
    for idx, line in enumerate(lines):
        if '<div class="qblock">' in line:
            if block_idx < len(renumbered_blocks):
                new_lines.append(renumbered_blocks[block_idx])
                block_idx += 1
            # else skip (extra blocks trimmed)
        else:
            new_lines.append(line)
    
    # If we had fewer qblock lines than renumbered blocks (shouldn't happen),
    # add remaining blocks before the closing section
    if block_idx < len(renumbered_blocks):
        print(f"WARNING: {len(renumbered_blocks) - block_idx} blocks remain unplaced")
    
    new_content = '\n'.join(new_lines)
    
    with open(HTML_FILE, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"\nDone! File updated with {len(renumbered_blocks)} questions.")
    
    # Verify
    with open(HTML_FILE, 'r', encoding='utf-8') as f:
        verify_content = f.read()
    
    qnum_count = len(re.findall(r'class="qnum"', verify_content))
    print(f"Verification - qnum count: {qnum_count}")
    
    # Check for remaining duplicates
    verify_blocks = qblock_pattern.findall(verify_content)
    seen_verify = set()
    dup_count = 0
    for block in verify_blocks:
        qa = extract_qa(block)
        if qa in seen_verify:
            dup_count += 1
        else:
            seen_verify.add(qa)
    print(f"Verification - remaining duplicates: {dup_count}")

if __name__ == '__main__':
    main()
